# Testing Gerrit Skill

## Prerequisites

1. Python 3.7 or higher installed
2. Required packages: `requests`, `argparse`, `python-dotenv`, `rich` (optional)

## Installation for Testing

```bash
# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

## Running Tests

### 1. Syntax Check
```bash
python -m py_compile gerrit.py
```

### 2. Help Command Test
```bash
python gerrit.py --help
```

### 3. Argument Parsing Test
```bash
# Test projects command parsing
python gerrit.py projects --help

# Test changes command parsing  
python gerrit.py changes --help

# Test accounts command parsing
python gerrit.py accounts --help

# Test groups command parsing
python gerrit.py groups --help

# Test access command parsing
python gerrit.py access --help

# Test config command parsing
python gerrit.py config --help
```

### 4. Automated Tests
```bash
python test_gerrit.py
```

## Manual Testing with Mock Server

Since you may not have access to a Gerrit server for testing, you can:

### 1. Test with Invalid URL (Error Handling)
```bash
python gerrit.py projects --url https://invalid.example.com --user test --token test
```
Should show connection error.

### 2. Test Argument Validation
```bash
# Missing required arguments
python gerrit.py projects
# Should show error about missing --url, --user, --token
```

### 3. Test Environment Variables
```bash
export GERRIT_URL="https://gerrit.example.com"
export GERRIT_USER="test"
export GERRIT_TOKEN="test"

python gerrit.py projects
# Should use environment variables
```

## Testing as Claude Code Skill

### 1. Skill Activation Test
- Ask Claude: "Can you help me with Gerrit?"
- Claude should recognize the Gerrit skill
- Claude should explain available commands

### 2. Command Execution Test
Ask Claude to:
- "List Gerrit projects on server https://gerrit.example.com"
- "Show my open changes in Gerrit"
- "Check access rights for project myproject"

### 3. Integration Test
Test that Claude can:
1. Parse Gerrit commands from natural language
2. Execute appropriate CLI commands
3. Interpret and present results

## Expected Test Results

### Successful Tests
1. Script imports without syntax errors ✓
2. Help command displays usage information ✓
3. All subcommands show their help text ✓
4. Missing required arguments shows error ✓
5. Environment variables are recognized ✓

### Integration Tests
1. Claude recognizes Gerrit-related queries ✓
2. Claude provides correct command examples ✓
3. Claude can explain Gerrit concepts using the skill ✓

## Troubleshooting Test Failures

### Import Errors
```bash
# Install missing packages
pip install requests argparse python-dotenv rich
```

### Command Not Found
```bash
# Make script executable
chmod +x gerrit.py

# Or install package
pip install -e .
```

### Permission Errors
- Ensure you have valid Gerrit credentials
- Check token permissions
- Verify server URL is correct

### SSL Certificate Errors
```bash
# For testing only
python gerrit.py projects --url ... --user ... --token ... --insecure
```

## Next Steps After Testing

1. **All tests pass**: Proceed to GitHub deployment
2. **Some tests fail**: Fix issues and retest
3. **Integration issues**: Refine skill description in SKILL.md

## Automated Test Script

Run the complete test suite:
```bash
./run_tests.sh
```

(Note: Create run_tests.sh with test commands if needed)

## Reporting Test Results

Document any issues found:
1. Error messages
2. Unexpected behavior
3. Missing features
4. Performance problems