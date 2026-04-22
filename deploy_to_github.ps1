# PowerShell script to deploy Gerrit CLI to GitHub
Write-Host "Gerrit CLI GitHub Deployment Script" -ForegroundColor Green
Write-Host "===================================" -ForegroundColor Green

# Step 1: Check Git installation
Write-Host "`n1. Checking Git installation..." -ForegroundColor Yellow
try {
    $gitVersion = git --version
    Write-Host "✓ Git found: $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Git not found. Please install Git from https://git-scm.com/downloads" -ForegroundColor Red
    exit 1
}

# Step 2: Initialize git repository
Write-Host "`n2. Initializing git repository..." -ForegroundColor Yellow
if (Test-Path ".git") {
    Write-Host "✓ Git repository already initialized" -ForegroundColor Green
} else {
    git init
    Write-Host "✓ Git repository initialized" -ForegroundColor Green
}

# Step 3: Configure git user (if not already configured)
Write-Host "`n3. Configuring git user..." -ForegroundColor Yellow
$userName = git config user.name
$userEmail = git config user.email

if (-not $userName) {
    Write-Host "Git user.name not configured. Please enter your name:" -ForegroundColor Yellow
    $name = Read-Host "Name"
    git config user.name "$name"
    Write-Host "✓ Git user.name configured" -ForegroundColor Green
} else {
    Write-Host "✓ Git user.name already configured: $userName" -ForegroundColor Green
}

if (-not $userEmail) {
    Write-Host "Git user.email not configured. Please enter your email:" -ForegroundColor Yellow
    $email = Read-Host "Email"
    git config user.email "$email"
    Write-Host "✓ Git user.email configured" -ForegroundColor Green
} else {
    Write-Host "✓ Git user.email already configured: $userEmail" -ForegroundColor Green
}

# Step 4: Add all files
Write-Host "`n4. Adding files to git..." -ForegroundColor Yellow
git add .
$fileCount = (git status --short | Measure-Object).Count
Write-Host "✓ Added $fileCount files to staging area" -ForegroundColor Green

# Step 5: Commit changes
Write-Host "`n5. Committing changes..." -ForegroundColor Yellow
git commit -m "Initial commit: Gerrit CLI tool with Claude Code skill support"
Write-Host "✓ Changes committed" -ForegroundColor Green

# Step 6: Create GitHub repository
Write-Host "`n6. Creating GitHub repository..." -ForegroundColor Yellow
Write-Host "`nPlease follow these steps to create a repository on GitHub:" -ForegroundColor Cyan
Write-Host "1. Go to https://github.com/new" -ForegroundColor White
Write-Host "2. Repository name: gerrit-cli" -ForegroundColor White
Write-Host "3. Description: 'A command-line interface for interacting with Gerrit Code Review via REST API'" -ForegroundColor White
Write-Host "4. Choose Public or Private" -ForegroundColor White
Write-Host "5. DO NOT initialize with README, .gitignore, or license" -ForegroundColor White
Write-Host "6. Click 'Create repository'" -ForegroundColor White

Write-Host "`nAfter creating the repository, you will see instructions for pushing existing repository." -ForegroundColor Cyan
Write-Host "Copy the commands for '…or push an existing repository from the command line'" -ForegroundColor Cyan

Write-Host "`nThe commands will look like:" -ForegroundColor White
Write-Host "  git remote add origin https://github.com/YOUR-USERNAME/gerrit-cli.git" -ForegroundColor Gray
Write-Host "  git branch -M main" -ForegroundColor Gray
Write-Host "  git push -u origin main" -ForegroundColor Gray

# Step 7: Ask for repository URL
Write-Host "`n7. Please enter your GitHub repository URL:" -ForegroundColor Yellow
Write-Host "Format: https://github.com/YOUR-USERNAME/gerrit-cli.git" -ForegroundColor White
$repoUrl = Read-Host "Repository URL"

if ($repoUrl) {
    Write-Host "`n8. Setting up remote and pushing..." -ForegroundColor Yellow
    git remote add origin $repoUrl
    git branch -M main
    git push -u origin main

    if ($LASTEXITCODE -eq 0) {
        Write-Host "`n✓ Successfully pushed to GitHub!" -ForegroundColor Green
        Write-Host "Repository: $repoUrl" -ForegroundColor Cyan
    } else {
        Write-Host "`n✗ Failed to push to GitHub. Please check the error above." -ForegroundColor Red
    }
} else {
    Write-Host "`n⚠ No repository URL provided. You can manually run:" -ForegroundColor Yellow
    Write-Host "  git remote add origin https://github.com/YOUR-USERNAME/gerrit-cli.git" -ForegroundColor Gray
    Write-Host "  git branch -M main" -ForegroundColor Gray
    Write-Host "  git push -u origin main" -ForegroundColor Gray
}

# Step 8: Summary
Write-Host "`n===================================" -ForegroundColor Green
Write-Host "Deployment Steps Summary:" -ForegroundColor Green
Write-Host "1. Created local git repository" -ForegroundColor White
Write-Host "2. Configured git user" -ForegroundColor White
Write-Host "3. Added and committed all files" -ForegroundColor White
Write-Host "4. Created GitHub repository (via web)" -ForegroundColor White
Write-Host "5. Pushed code to GitHub" -ForegroundColor White

Write-Host "`nNext steps:" -ForegroundColor Cyan
Write-Host "• Visit your repository: $repoUrl" -ForegroundColor White
Write-Host "• Set up environment variables (see INSTALL_CLAUDE.md)" -ForegroundColor White
Write-Host "• Test the skill in Claude Code" -ForegroundColor White

Write-Host "`nPress any key to exit..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")