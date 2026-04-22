# Claude Code Skill Installation

This guide explains how to install and use the Gerrit skill in Claude Code.

## Prerequisites

1. **Claude Code** installed and running
2. **Python 3.7+** with required packages
3. **Gerrit credentials** (URL, username, token)

## Installation Methods

### Method 1: Manual Installation (Recommended)

#### Step 1: Clone or Download
```bash
# Clone the repository
git clone https://github.com/yourusername/gerrit-cli.git
cd gerrit-cli

# Or download the SKILL.md file directly
curl -O https://raw.githubusercontent.com/yourusername/gerrit-cli/main/SKILL.md
```

#### Step 2: Install Python Dependencies
```bash
pip install -r requirements.txt
```

#### Step 3: Install the CLI Tool
```bash
# Option A: Install as package
pip install -e .

# Option B: Use directly
chmod +x gerrit.py
```

#### Step 4: Install the Skill in Claude Code
```bash
# Create skills directory if it doesn't exist
mkdir -p ~/.claude/skills

# Copy the skill file
cp SKILL.md ~/.claude/skills/gerrit.md
```

**Note**: The skill file must have a `.md` extension and be placed in the skills directory.

### Method 2: Using Claude Code Skill Manager

If Claude Code has a skill manager, you can:
1. Open Claude Code settings
2. Go to Skills / Extensions
3. Add skill from URL: `https://github.com/yourusername/gerrit-cli`
4. Follow prompts to install

### Method 3: Environment Setup

#### Set Environment Variables
```bash
# Add to your shell profile (~/.bashrc, ~/.zshrc, or ~/.profile)
export GERRIT_URL="https://gerrit.example.com"
export GERRIT_USER="your-username"
export GERRIT_TOKEN="your-token"

# Apply changes
source ~/.bashrc
```

#### Windows (Command Prompt)
```cmd
setx GERRIT_URL "https://gerrit.example.com"
setx GERRIT_USER "your-username"
setx GERRIT_TOKEN "your-token"
```

#### Windows (PowerShell)
```powershell
[Environment]::SetEnvironmentVariable("GERRIT_URL", "https://gerrit.example.com", "User")
[Environment]::SetEnvironmentVariable("GERRIT_USER", "your-username", "User")
[Environment]::SetEnvironmentVariable("GERRIT_TOKEN", "your-token", "User")
```

## Verification

### Test CLI Installation
```bash
# Test help command
gerrit --help

# Or if not installed globally
python gerrit.py --help
```

### Test Skill Activation in Claude Code
1. Start a new Claude Code session
2. Ask: "Can you help me with Gerrit?"
3. Claude should recognize the skill and show Gerrit commands

## Usage Examples

### Within Claude Code
Ask Claude to:
- "List all Gerrit projects on our server"
- "Show my open changes in Gerrit"
- "Check who has access to project X"
- "Get information about user Y"

### Direct CLI Usage
```bash
# List projects
gerrit projects --url $GERRIT_URL --user $GERRIT_USER --token $GERRIT_TOKEN

# Query changes
gerrit changes --query "status:open" --limit 10 --url ... --user ... --token ...
```

## Skill Configuration

### Customizing Skill Behavior
You can modify `~/.claude/skills/gerrit.md` to:
1. Change activation triggers
2. Add custom examples
3. Modify command suggestions

### Multiple Gerrit Servers
Create separate skill files for different servers:
```bash
# Server 1
cp SKILL.md ~/.claude/skills/gerrit-server1.md
# Edit to use GERRIT_URL_SERVER1, etc.

# Server 2  
cp SKILL.md ~/.claude/skills/gerrit-server2.md
# Edit to use GERRIT_URL_SERVER2, etc.
```

Set corresponding environment variables.

## Troubleshooting

### Skill Not Recognized
1. **Check file location**: `ls ~/.claude/skills/`
2. **Check file extension**: Must be `.md`
3. **Restart Claude Code**: Skills load at startup
4. **Check skill format**: Valid SKILL.md format required

### CLI Command Not Found
1. **Check PATH**: `echo $PATH`
2. **Install globally**: `pip install -e .`
3. **Use direct path**: `python /path/to/gerrit.py`

### Authentication Errors
1. **Check credentials**: Verify URL, username, token
2. **Test with curl**:
   ```bash
   curl -u username:token https://gerrit.example.com/a/projects/
   ```
3. **Check token permissions**: Ensure token has required scopes

### Claude Code Integration Issues
1. **Check Claude Code version**: Update to latest
2. **Check skill syntax**: Validate SKILL.md structure
3. **Enable debug mode**: Check Claude Code logs

## Advanced Configuration

### Git Integration
Add Gerrit as remote:
```bash
git remote add gerrit ssh://username@gerrit.example.com:29418/project
```

### IDE Integration
Add to VS Code tasks (`tasks.json`):
```json
{
  "label": "Gerrit: My Changes",
  "type": "shell",
  "command": "gerrit changes --query 'owner:self status:open'",
  "group": "build"
}
```

### Shell Aliases
Add to `~/.bashrc`:
```bash
alias gproj="gerrit projects --url \$GERRIT_URL --user \$GERRIT_USER --token \$GERRIT_TOKEN"
alias gchanges="gerrit changes --query 'status:open' --url \$GERRIT_URL --user \$GERRIT_USER --token \$GERRIT_TOKEN"
alias gme="gerrit accounts --self --url \$GERRIT_URL --user \$GERRIT_USER --token \$GERRIT_TOKEN"
```

## Updating the Skill

### Update from GitHub
```bash
cd /path/to/gerrit-cli
git pull origin main

# Update skill file
cp SKILL.md ~/.claude/skills/gerrit.md

# Update Python package
pip install --upgrade -e .
```

### Manual Updates
1. Edit `~/.claude/skills/gerrit.md`
2. Add new commands or examples
3. Test with Claude Code

## Uninstallation

### Remove Skill
```bash
rm ~/.claude/skills/gerrit.md
```

### Uninstall CLI
```bash
pip uninstall gerrit-cli
```

### Remove Environment Variables
Edit shell profile and remove Gerrit variables.

## Support

- **Skill issues**: Check `SKILL.md` syntax and location
- **CLI issues**: Run `gerrit --debug` for detailed output
- **Integration issues**: Check Claude Code logs
- **Documentation**: See `README.md` and `SKILL.md`

## Contributing

To contribute to the skill:
1. Fork the repository
2. Make changes to `SKILL.md` or `gerrit.py`
3. Test thoroughly
4. Submit pull request

## License

This skill is part of the Gerrit CLI project, licensed under MIT.