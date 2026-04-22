# Gerrit CLI Tool

A command-line interface for interacting with Gerrit Code Review via REST API.

## Features

- **Projects Management**: List projects, get project details
- **Changes Query**: Search changes, get change details with comments and labels
- **Accounts Management**: Get user information, email addresses, SSH keys
- **Groups Management**: List groups, get group details with members
- **Access Control**: View project access rights
- **Server Configuration**: Get Gerrit server configuration

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Install from PyPI (Recommended)

```bash
pip install gerrit-cli
```

### Install from source

```bash
git clone https://github.com/yourusername/gerrit-cli.git
cd gerrit-cli
pip install -r requirements.txt
pip install -e .
```

### Install as executable

```bash
# Make the script executable
chmod +x gerrit.py

# Optional: Add to PATH
sudo cp gerrit.py /usr/local/bin/gerrit
```

## Configuration

### Environment Variables (Optional)

Set these environment variables to avoid repeating command-line arguments:

```bash
export GERRIT_URL="https://gerrit.example.com"
export GERRIT_USER="your-username"
export GERRIT_TOKEN="your-token-or-password"
```

### Gerrit Personal Access Token

1. Log into your Gerrit instance
2. Go to **Settings** → **HTTP Credentials**
3. Generate a new password (or use existing credentials)
4. Use this as your token

## Usage

### Basic Syntax

```bash
gerrit <command> [options] --url <URL> --user <USER> --token <TOKEN>
```

### Examples

#### 1. List all projects

```bash
gerrit projects --url https://gerrit.example.com --user alice --token xxxx
```

#### 2. Get specific project details

```bash
gerrit projects --project myproject --url ... --user ... --token ...
```

#### 3. Query open changes

```bash
gerrit changes --query "status:open" --url ... --user ... --token ...
```

#### 4. Get change details with comments

```bash
gerrit changes --change-id myproject~master~I1234567890 --comments --url ... --user ... --token ...
```

#### 5. Get current user information

```bash
gerrit accounts --self --details --emails --url ... --user ... --token ...
```

#### 6. List all groups

```bash
gerrit groups --members --include-groups --url ... --user ... --token ...
```

#### 7. Check project access rights

```bash
gerrit access --project myproject --url ... --user ... --token ...
```

#### 8. Get server configuration

```bash
gerrit config --all --url ... --user ... --token ...
```

## Command Reference

### Global Options

| Option | Description | Required |
|--------|-------------|----------|
| `--url <URL>` | Gerrit server URL (e.g., `https://gerrit.example.com`) | Yes |
| `--user <USER>` | Authentication username | Yes |
| `--token <TOKEN>` | Personal access token or password | Yes |
| `--insecure` | Skip SSL certificate verification (for testing only) | No |
| `--debug` | Enable debug output | No |
| `--json` | Output as JSON (default) | No |
| `--table` | Output as table | No |

### Commands

#### `projects`
List projects or get project details.

Options:
- `--project <NAME>`: Get specific project
- `--limit <N>`: Limit results (default: 50)
- `--skip <N>`: Skip first N projects
- `--prefix <PREFIX>`: Filter by name prefix
- `--description`: Include descriptions
- `--state <STATE>`: Filter by state (`ACTIVE`, `READ_ONLY`, `HIDDEN`)

#### `changes`
Query changes or get change details.

Options:
- `--query <QUERY>`: Gerrit search query
- `--change-id <ID>`: Get specific change
- `--limit <N>`: Limit results (default: 25)
- `--skip <N>`: Skip first N changes
- `--o <OPTION>`: Output options (repeatable)
- `--comments`: Include comments
- `--messages`: Include messages
- `--labels`: Include labels

#### `accounts`
Get account information.

Options:
- `--account-id <ID>`: Get specific account
- `--self`: Get current user (default)
- `--details`: Include detailed information
- `--emails`: Include email addresses
- `--ssh-keys`: Include SSH public keys

#### `groups`
List groups or get group details.

Options:
- `--group <NAME>`: Get specific group
- `--owned`: Only show owned groups
- `--members`: Include members
- `--include-groups`: Include subgroups

#### `access`
Get project access rights.

Options:
- `--project <NAME>`: Project name (required)
- `--branch <BRANCH>`: Specific branch
- `--as-user <USER>`: View as another user

#### `config`
Get server configuration.

Options:
- `--section <NAME>`: Specific configuration section
- `--all`: Get all configuration

## Output Formats

### JSON (Default)
```bash
gerrit projects --url ... --user ... --token ... --json
```

### Table
```bash
gerrit projects --url ... --user ... --token ... --table
```

Note: Table format requires the `rich` package to be installed.

## Error Handling

Common error codes and meanings:

- **401**: Authentication failed - check credentials
- **403**: Permission denied - insufficient privileges
- **404**: Resource not found
- **5xx**: Server error

## Development

### Setup Development Environment

```bash
git clone https://github.com/yourusername/gerrit-cli.git
cd gerrit-cli
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### Running Tests

```bash
python -m pytest tests/
```

### Code Style

```bash
black gerrit.py
isort gerrit.py
flake8 gerrit.py
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Run tests and ensure they pass
6. Submit a pull request

## License

MIT License - see LICENSE file for details.

## Support

- Issues: [GitHub Issues](https://github.com/yourusername/gerrit-cli/issues)
- Documentation: [Full Documentation](https://github.com/yourusername/gerrit-cli/wiki)

## Acknowledgments

- Gerrit Code Review team for the REST API
- Requests library for HTTP client
- Rich library for beautiful terminal output