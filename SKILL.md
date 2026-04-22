# Gerrit Code Review Skill

## Description
Interact with Gerrit Code Review servers via REST API to query projects, changes, users, groups, access rights, and server configuration.

## Activation
This skill activates when the user asks about:
- Gerrit projects, repositories, or code reviews
- Gerrit changes, patches, or code reviews
- Gerrit users, accounts, or permissions
- Gerrit groups, access control, or permissions
- Gerrit server configuration or settings
- Querying or searching Gerrit data

## Prerequisites
1. Python 3.7 or higher installed
2. Required packages: `requests`, `argparse`, `python-dotenv`, `rich` (optional for table output)
3. Gerrit server URL and authentication credentials

## Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/gerrit-cli.git
cd gerrit-cli

# Install dependencies
pip install -r requirements.txt

# Install the package
pip install -e .
```

## Configuration
Set environment variables to avoid repeating credentials:
```bash
export GERRIT_URL="https://gerrit.example.com"
export GERRIT_USER="your-username"
export GERRIT_TOKEN="your-token-or-password"
```

## Commands

### Projects
```bash
# List all projects
gerrit projects --url $GERRIT_URL --user $GERRIT_USER --token $GERRIT_TOKEN

# Get specific project
gerrit projects --project myproject --url ... --user ... --token ...

# List with filters
gerrit projects --state ACTIVE --limit 20 --description --url ... --user ... --token ...
```

### Changes
```bash
# Query open changes
gerrit changes --query "status:open project:myproject" --url ... --user ... --token ...

# Get specific change with comments
gerrit changes --change-id myproject~master~I1234567890 --comments --labels --url ... --user ... --token ...

# Search changes with options
gerrit changes --query "owner:self" --limit 10 --skip 5 --o CURRENT_REVISION --url ... --user ... --token ...
```

### Accounts
```bash
# Get current user info
gerrit accounts --self --details --emails --url ... --user ... --token ...

# Get specific user
gerrit accounts --account-id alice --details --ssh-keys --url ... --user ... --token ...
```

### Groups
```bash
# List all groups
gerrit groups --members --include-groups --url ... --user ... --token ...

# Get specific group
gerrit groups --group Administrators --members --url ... --user ... --token ...
```

### Access
```bash
# Get project access rights
gerrit access --project myproject --url ... --user ... --token ...

# Get branch-specific access
gerrit access --project myproject --branch refs/heads/master --url ... --user ... --token ...
```

### Config
```bash
# Get all server configuration
gerrit config --all --url ... --user ... --token ...

# Get specific configuration section
gerrit config --section auth --url ... --user ... --token ...
```

## Output Formats

### JSON (Default)
```bash
gerrit projects --url ... --user ... --token ... --json
```

### Table (requires rich package)
```bash
gerrit projects --url ... --user ... --token ... --table
```

## Examples

### Common Workflows

1. **Review your open changes:**
```bash
gerrit changes --query "owner:self status:open" --limit 10 --comments --url ... --user ... --token ...
```

2. **Check project access before contributing:**
```bash
gerrit access --project target-project --url ... --user ... --token ...
```

3. **Find all active projects:**
```bash
gerrit projects --state ACTIVE --description --limit 50 --url ... --user ... --token ...
```

4. **Get user information:**
```bash
gerrit accounts --account-id contributor@example.com --details --emails --url ... --user ... --token ...
```

## Error Handling

| Error Code | Meaning | Solution |
|------------|---------|----------|
| 401 | Authentication failed | Check credentials, ensure token is valid |
| 403 | Permission denied | User lacks required permissions |
| 404 | Resource not found | Check resource name/identifier |
| 5xx | Server error | Check Gerrit server status |

## Troubleshooting

### SSL Certificate Issues
```bash
# For testing only
gerrit projects --url ... --user ... --token ... --insecure
```

### Debug Mode
```bash
gerrit projects --url ... --user ... --token ... --debug
```

### Missing Dependencies
```bash
pip install requests argparse python-dotenv rich
```

## Integration with Claude Code

This skill can be used within Claude Code sessions to:
1. Query Gerrit data during code reviews
2. Check project permissions before making changes
3. Look up user information for collaboration
4. Monitor changes and reviews

## Development

### File Structure
```
gerrit-cli/
├── gerrit.py          # Main CLI implementation
├── requirements.txt   # Python dependencies
├── pyproject.toml     # Package configuration
├── README.md          # User documentation
├── SKILL.md          # This skill documentation
├── LICENSE           # MIT License
└── .gitignore        # Git ignore file
```

### Testing
```bash
python test_gerrit.py
```

## References
- [Gerrit REST API Documentation](https://review.gerrithub.io/Documentation/rest-api.html)
- [Gerrit Code Review](https://www.gerritcodereview.com/)

## Author
Your Name <your.email@example.com>

## License
MIT