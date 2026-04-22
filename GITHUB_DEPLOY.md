# GitHub Deployment Guide

This guide explains how to deploy the Gerrit CLI tool to GitHub.

## Prerequisites

1. **GitHub account** - [Sign up](https://github.com/join) if you don't have one
2. **Git installed** - [Download Git](https://git-scm.com/downloads)
3. **GitHub CLI (optional)** - [Install gh](https://cli.github.com/)

## Method 1: Using GitHub CLI (Recommended)

### 1. Login to GitHub CLI
```bash
gh auth login
```

### 2. Create New Repository
```bash
gh repo create gerrit-cli \
  --description "A command-line interface for interacting with Gerrit Code Review via REST API" \
  --public \
  --license MIT \
  --push \
  --source=. \
  --remote=origin
```

### 3. Push Existing Code (if repo already exists)
```bash
# Initialize git
git init

# Add all files
git add .

# Commit changes
git commit -m "Initial commit: Gerrit CLI tool"

# Add remote
git remote add origin https://github.com/yourusername/gerrit-cli.git

# Push to GitHub
git push -u origin main
```

## Method 2: Using Git Commands

### 1. Initialize Local Repository
```bash
git init
```

### 2. Configure Git
```bash
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

### 3. Add Files
```bash
git add .
```

### 4. Commit Changes
```bash
git commit -m "Initial commit: Gerrit CLI tool"
```

### 5. Create Repository on GitHub
1. Go to [GitHub](https://github.com)
2. Click the "+" icon in top-right, select "New repository"
3. Repository name: `gerrit-cli`
4. Description: "A command-line interface for interacting with Gerrit Code Review via REST API"
5. Choose Public or Private
6. **Do NOT** initialize with README, .gitignore, or license (we already have them)
7. Click "Create repository"

### 6. Push to GitHub
```bash
git remote add origin https://github.com/yourusername/gerrit-cli.git
git branch -M main
git push -u origin main
```

## Method 3: Using GitHub Web Interface

### 1. Create New Repository
1. Go to [GitHub New Repository](https://github.com/new)
2. Fill in repository details (same as Method 2, Step 5)
3. **Initialize with:**
   - ☑ Add a README file (will be overwritten)
   - ☐ Add .gitignore (we have our own)
   - ☐ Choose a license (we have MIT license)
4. Click "Create repository"

### 2. Upload Files
1. On the repository page, click "Add file" → "Upload files"
2. Drag and drop all project files:
   - `gerrit.py`
   - `requirements.txt`
   - `README.md`
   - `SKILL.md`
   - `pyproject.toml`
   - `LICENSE`
   - `.gitignore`
   - `test_gerrit.py`
   - `TESTING.md`
   - `run_tests.bat`
   - `gerrit-skill.md` (optional)
3. Click "Commit changes"

### 3. Overwrite README (if initialized)
If you initialized with README, you'll need to:
1. Edit the README.md file
2. Replace contents with our README.md
3. Commit changes

## Repository Structure

Your repository should contain:
```
gerrit-cli/
├── gerrit.py              # Main CLI implementation
├── requirements.txt       # Python dependencies
├── pyproject.toml        # Package configuration
├── README.md             # User documentation
├── SKILL.md              # Claude Code skill documentation
├── LICENSE               # MIT License
├── .gitignore            # Git ignore rules
├── test_gerrit.py        # Test script
├── TESTING.md            # Testing guide
├── run_tests.bat         # Windows test runner
└── gerrit-skill.md       # Original skill spec (optional)
```

## Post-Deployment Steps

### 1. Set Up GitHub Actions (Optional)
Create `.github/workflows/python-test.yml`:
```yaml
name: Python Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.x'
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
    - name: Run tests
      run: |
        python test_gerrit.py
```

### 2. Configure Repository Settings
1. Go to **Settings** → **Pages** (optional, for documentation)
2. Go to **Settings** → **Actions** → **General** (configure permissions)
3. Go to **Settings** → **Branches** → **Add branch protection rule** (protect main branch)

### 3. Create Releases
```bash
# Create tag
git tag v1.0.0
git push origin v1.0.0

# Create release with GitHub CLI
gh release create v1.0.0 \
  --title "v1.0.0" \
  --notes "Initial release of Gerrit CLI"
```

## Publishing to PyPI

### 1. Build Package
```bash
pip install build twine
python -m build
```

### 2. Upload to PyPI
```bash
twine upload dist/*
```

### 3. Install from PyPI
```bash
pip install gerrit-cli
```

## Integrating with Claude Code

### 1. Skill Installation
Users can install the skill by:
1. Cloning the repository
2. Placing `SKILL.md` in their Claude Code skills directory
3. Configuring environment variables

### 2. Skill Usage
Once installed, Claude Code can:
- Recognize Gerrit-related queries
- Execute appropriate CLI commands
- Interpret and present results

## Troubleshooting

### Authentication Issues
```bash
# Check git credentials
git config --list | grep credential

# Update credentials
git credential reject
git credential fill
```

### Push Rejected
```bash
# Pull changes first
git pull origin main --rebase

# Force push (use with caution)
git push -f origin main
```

### File Too Large
```bash
# Remove large files
git rm --cached large-file.txt

# Use git-lfs for large files
git lfs install
git lfs track "*.bin"
```

## Next Steps

1. **Test the deployment**: Visit `https://github.com/yourusername/gerrit-cli`
2. **Share the repository**: Share with team members or community
3. **Collect feedback**: Create issues for bugs and feature requests
4. **Maintain updates**: Regular updates and improvements

## Support

For deployment issues:
- [GitHub Help](https://help.github.com)
- [Git Documentation](https://git-scm.com/doc)
- [GitHub CLI Documentation](https://cli.github.com/manual/)

## License

This deployment guide is part of the Gerrit CLI project, licensed under MIT.