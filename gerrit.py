#!/usr/bin/env python3
"""
Gerrit CLI Tool - Interact with Gerrit Code Review via REST API
"""

import argparse
import sys
import json
import os
from typing import Dict, List, Optional, Any
import requests
from requests.auth import HTTPBasicAuth
from urllib.parse import urljoin

class GerritClient:
    """Client for Gerrit REST API"""

    def __init__(self, base_url: str, username: str, token: str, insecure: bool = False):
        self.base_url = base_url.rstrip('/')
        self.auth = HTTPBasicAuth(username, token)
        self.session = requests.Session()
        self.session.auth = self.auth

        # Gerrit requires a prefix for authenticated requests
        self.api_prefix = "/a/"

        # Set up session
        self.session.headers.update({
            'User-Agent': 'Gerrit-CLI/1.0',
            'Accept': 'application/json'
        })

        if insecure:
            import urllib3
            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
            self.session.verify = False

    def _make_url(self, endpoint: str) -> str:
        """Construct full API URL"""
        return urljoin(self.base_url, self.api_prefix + endpoint.lstrip('/'))

    def _handle_response(self, response: requests.Response) -> Dict:
        """Handle Gerrit API response"""
        if response.status_code == 200:
            # Gerrit API returns JSON with magic prefix line
            content = response.text.strip()
            if content.startswith(")]}'"):
                content = content[4:]
            return json.loads(content) if content else {}
        elif response.status_code == 204:
            return {}
        else:
            response.raise_for_status()

    def get_projects(self, limit: int = 50, skip: int = 0, prefix: str = None,
                     description: bool = False, state: str = None) -> Dict:
        """Get list of projects"""
        params = {
            'n': limit,
            'S': skip,
            'm': prefix,
            'd': description,
            'state': state
        }
        # Remove None values
        params = {k: v for k, v in params.items() if v is not None}

        response = self.session.get(self._make_url('projects/'), params=params)
        return self._handle_response(response)

    def get_project(self, project_name: str) -> Dict:
        """Get specific project details"""
        response = self.session.get(self._make_url(f'projects/{project_name}'))
        return self._handle_response(response)

    def get_changes(self, query: str = None, limit: int = 25, skip: int = 0,
                    options: List[str] = None, include_comments: bool = False,
                    include_messages: bool = False, include_labels: bool = False) -> List[Dict]:
        """Query changes"""
        params = {
            'q': query,
            'n': limit,
            'S': skip,
            'o': ','.join(options) if options else None,
            'comments': include_comments,
            'messages': include_messages,
            'labels': include_labels
        }
        params = {k: v for k, v in params.items() if v is not None}

        response = self.session.get(self._make_url('changes/'), params=params)
        return self._handle_response(response)

    def get_change(self, change_id: str, options: List[str] = None) -> Dict:
        """Get specific change details"""
        params = {'o': ','.join(options) if options else None}
        params = {k: v for k, v in params.items() if v is not None}

        response = self.session.get(self._make_url(f'changes/{change_id}'), params=params)
        return self._handle_response(response)

    def get_account(self, account_id: str = None, details: bool = False,
                   emails: bool = False, ssh_keys: bool = False) -> Dict:
        """Get account information"""
        if account_id:
            endpoint = f'accounts/{account_id}'
        else:
            endpoint = 'accounts/self'

        params = {
            'details': details,
            'emails': emails,
            'ssh-keys': ssh_keys
        }
        params = {k: v for k, v in params.items() if v}

        response = self.session.get(self._make_url(endpoint), params=params)
        return self._handle_response(response)

    def get_groups(self, group_name: str = None, owned: bool = False,
                  members: bool = False, include_groups: bool = False) -> Dict:
        """Get groups information"""
        if group_name:
            endpoint = f'groups/{group_name}'
        else:
            endpoint = 'groups/'

        params = {
            'owned': owned,
            'members': members,
            'include-groups': include_groups
        }
        params = {k: v for k, v in params.items() if v}

        response = self.session.get(self._make_url(endpoint), params=params)
        return self._handle_response(response)

    def get_access(self, project_name: str, branch: str = None, as_user: str = None) -> Dict:
        """Get project access rights"""
        endpoint = f'projects/{project_name}/access'

        params = {
            'branch': branch,
            'as-user': as_user
        }
        params = {k: v for k, v in params.items() if v is not None}

        response = self.session.get(self._make_url(endpoint), params=params)
        return self._handle_response(response)

    def get_config(self, section: str = None) -> Dict:
        """Get server configuration"""
        if section:
            endpoint = f'config/server/{section}'
        else:
            endpoint = 'config/server/'

        response = self.session.get(self._make_url(endpoint))
        return self._handle_response(response)


def format_output(data: Any, json_output: bool = True) -> str:
    """Format output as JSON or table"""
    if json_output:
        return json.dumps(data, indent=2, ensure_ascii=False)
    else:
        # Simple table formatting for lists
        if isinstance(data, list):
            if not data:
                return "No results"
            # Try to create a simple table
            try:
                from rich.console import Console
                from rich.table import Table
                console = Console()
                table = Table()

                # Get first item to determine columns
                first_item = data[0]
                if isinstance(first_item, dict):
                    for key in first_item.keys():
                        table.add_column(str(key))

                    for item in data:
                        table.add_row(*[str(item.get(key, '')) for key in first_item.keys()])

                    with console.capture() as capture:
                        console.print(table)
                    return capture.get()
            except ImportError:
                # Fallback to simple text format
                result = []
                for i, item in enumerate(data, 1):
                    result.append(f"{i}. {item}")
                return "\n".join(result)
        elif isinstance(data, dict):
            # Pretty print dictionaries
            result = []
            for key, value in data.items():
                result.append(f"{key}: {value}")
            return "\n".join(result)
        else:
            return str(data)


def main():
    parser = argparse.ArgumentParser(
        description='Gerrit CLI - Interact with Gerrit Code Review via REST API',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  gerrit projects --url https://gerrit.example.com --user alice --token xxxx
  gerrit changes --query "status:open" --url ... --user ... --token ...
  gerrit accounts --self --url ... --user ... --token ...
        """
    )

    # Global arguments
    parser.add_argument('--url', required=True, help='Gerrit server URL (e.g., https://gerrit.example.com)')
    parser.add_argument('--user', required=True, help='Authentication username')
    parser.add_argument('--token', required=True, help='Personal access token or password')
    parser.add_argument('--insecure', action='store_true', help='Skip SSL certificate verification (for testing only)')
    parser.add_argument('--debug', action='store_true', help='Enable debug output')
    parser.add_argument('--json', action='store_true', default=True, help='Output as JSON (default)')
    parser.add_argument('--table', action='store_true', help='Output as table')

    # Subcommands
    subparsers = parser.add_subparsers(dest='command', help='Available commands', required=True)

    # projects command
    projects_parser = subparsers.add_parser('projects', help='List projects or get project details')
    projects_group = projects_parser.add_mutually_exclusive_group()
    projects_group.add_argument('--project', help='Get specific project details')
    projects_group.add_argument('--list', action='store_true', default=True, help='List projects (default)')
    projects_parser.add_argument('--limit', type=int, default=50, help='Limit number of projects (default: 50)')
    projects_parser.add_argument('--skip', type=int, default=0, help='Skip first N projects (default: 0)')
    projects_parser.add_argument('--prefix', help='Only show projects with name starting with prefix')
    projects_parser.add_argument('--description', action='store_true', help='Include project descriptions')
    projects_parser.add_argument('--state', choices=['ACTIVE', 'READ_ONLY', 'HIDDEN'], help='Filter by project state')

    # changes command
    changes_parser = subparsers.add_parser('changes', help='Query changes or get change details')
    changes_group = changes_parser.add_mutually_exclusive_group(required=True)
    changes_group.add_argument('--query', help='Gerrit search query (e.g., "status:open project:myproject")')
    changes_group.add_argument('--change-id', help='Get specific change details')
    changes_parser.add_argument('--limit', type=int, default=25, help='Limit number of changes (default: 25)')
    changes_parser.add_argument('--skip', type=int, default=0, help='Skip first N changes (default: 0)')
    changes_parser.add_argument('--o', action='append', help='Output options (e.g., CURRENT_REVISION,CURRENT_COMMIT)')
    changes_parser.add_argument('--comments', action='store_true', help='Include comments')
    changes_parser.add_argument('--messages', action='store_true', help='Include messages')
    changes_parser.add_argument('--labels', action='store_true', help='Include labels')

    # accounts command
    accounts_parser = subparsers.add_parser('accounts', help='Get account information')
    accounts_group = accounts_parser.add_mutually_exclusive_group()
    accounts_group.add_argument('--account-id', help='Get specific account details (username or email)')
    accounts_group.add_argument('--self', action='store_true', default=True, help='Get current user info (default)')
    accounts_parser.add_argument('--details', action='store_true', help='Include detailed information')
    accounts_parser.add_argument('--emails', action='store_true', help='Include email addresses')
    accounts_parser.add_argument('--ssh-keys', action='store_true', help='Include SSH public keys')

    # groups command
    groups_parser = subparsers.add_parser('groups', help='List groups or get group details')
    groups_group = groups_parser.add_mutually_exclusive_group()
    groups_group.add_argument('--group', help='Get specific group details')
    groups_group.add_argument('--list', action='store_true', default=True, help='List groups (default)')
    groups_parser.add_argument('--owned', action='store_true', help='Only show groups owned by current user')
    groups_parser.add_argument('--members', action='store_true', help='Include group members')
    groups_parser.add_argument('--include-groups', action='store_true', help='Include subgroups')

    # access command
    access_parser = subparsers.add_parser('access', help='Get project access rights')
    access_parser.add_argument('--project', required=True, help='Project name')
    access_parser.add_argument('--branch', help='Specific branch')
    access_parser.add_argument('--as-user', help='View access rights as another user')

    # config command
    config_parser = subparsers.add_parser('config', help='Get server configuration')
    config_parser.add_argument('--section', help='Specific configuration section (e.g., auth, gerrit)')
    config_parser.add_argument('--all', action='store_true', help='Get all configuration')

    args = parser.parse_args()

    # Determine output format
    json_output = args.json or not args.table

    # Check environment variables for missing arguments
    if not args.url:
        args.url = os.getenv('GERRIT_URL')
    if not args.user:
        args.user = os.getenv('GERRIT_USER')
    if not args.token:
        args.token = os.getenv('GERRIT_TOKEN')

    # Validate required arguments
    if not args.url or not args.user or not args.token:
        print("Error: Missing required arguments. Provide --url, --user, and --token or set GERRIT_URL, GERRIT_USER, GERRIT_TOKEN environment variables.", file=sys.stderr)
        sys.exit(1)

    try:
        # Create client
        client = GerritClient(args.url, args.user, args.token, args.insecure)

        # Execute command
        if args.command == 'projects':
            if args.project:
                result = client.get_project(args.project)
            else:
                result = client.get_projects(
                    limit=args.limit,
                    skip=args.skip,
                    prefix=args.prefix,
                    description=args.description,
                    state=args.state
                )

        elif args.command == 'changes':
            if args.change_id:
                result = client.get_change(args.change_id, args.o)
            else:
                result = client.get_changes(
                    query=args.query,
                    limit=args.limit,
                    skip=args.skip,
                    options=args.o,
                    include_comments=args.comments,
                    include_messages=args.messages,
                    include_labels=args.labels
                )

        elif args.command == 'accounts':
            account_id = args.account_id if hasattr(args, 'account_id') and args.account_id else None
            result = client.get_account(
                account_id=account_id,
                details=args.details,
                emails=args.emails,
                ssh_keys=args.ssh_keys
            )

        elif args.command == 'groups':
            if args.group:
                result = client.get_groups(
                    group_name=args.group,
                    owned=args.owned,
                    members=args.members,
                    include_groups=args.include_groups
                )
            else:
                result = client.get_groups(
                    owned=args.owned,
                    members=args.members,
                    include_groups=args.include_groups
                )

        elif args.command == 'access':
            result = client.get_access(
                project_name=args.project,
                branch=args.branch,
                as_user=args.as_user
            )

        elif args.command == 'config':
            if args.all or not args.section:
                result = client.get_config()
            else:
                result = client.get_config(args.section)

        else:
            print(f"Unknown command: {args.command}", file=sys.stderr)
            sys.exit(1)

        # Output result
        print(format_output(result, json_output))

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}", file=sys.stderr)
        if args.debug:
            print(f"Details: {e.response.text if hasattr(e, 'response') else str(e)}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        if args.debug:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()