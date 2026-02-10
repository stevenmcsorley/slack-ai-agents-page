# Live Test Repository Setup Guide

## Overview
This guide will help you deploy the Code Review Partner bot to a test GitHub repository for live testing.

## Prerequisites
1. A GitHub account
2. An OpenAI API key (for GPT-4 analysis)

## Step 1: Create a Test Repository

1. Go to https://github.com/new
2. Create a new repository named `code-review-partner-test`
3. Make it **public** (for easier testing)
4. Don't initialize with README, .gitignore, or license

## Step 2: Set Up Local Repository

```bash
# Clone your new repository
mkdir code-review-partner-test
cd code-review-partner-test

git init
git remote add origin https://github.com/YOUR_USERNAME/code-review-partner-test.git
```

## Step 3: Copy All Files from This Workspace

Copy these files from your current workspace to the new repository:

```bash
# Copy the directory structure
mkdir -p .github/workflows
mkdir -p scripts
mkdir -p tests

# Copy workflow file
cp /path/to/workspace/.github/workflows/code-review-partner.yml .github/workflows/

# Copy Python scripts
cp /path/to/workspace/scripts/code_review_agent.py scripts/
cp /path/to/workspace/scripts/review_history_analyzer.py scripts/

# Copy configuration files
cp /path/to/workspace/requirements.txt .
cp /path/to/workspace/.pylintrc .
cp /path/to/workspace/.gitignore .

# Copy test files
cp /path/to/workspace/test_example.py .
cp /path/to/workspace/test_bot_analysis.py .
cp /path/to/workspace/data.json .
```

## Step 4: Create Essential Files

### `.gitignore`
```
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv/
env/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
*.log

# Secrets
.env
secrets.json

# Test outputs
review-report.md
bandit-report.json
```

### `README.md`
```markdown
# Code Review Partner Test Repository

This repository contains a test setup for the Code Review Partner bot.

## What This Does

When you create a pull request, the bot will:
1. Run static analysis (black, pylint, mypy, bandit)
2. Analyze code patterns
3. Generate AI-powered review comments
4. Post the review as a comment on the PR

## How to Test

1. Create a new branch:
   ```bash
   git checkout -b test-pr
   ```

2. Make some changes to `test_example.py` or create new Python files

3. Commit and push:
   ```bash
   git add .
   git commit -m "Test changes for code review"
   git push origin test-pr
   ```

4. Go to GitHub and create a pull request from `test-pr` to `main`

5. Wait for the bot to run (check Actions tab)

6. Review the bot's comments on your PR
```

## Step 5: Set Up GitHub Secrets

1. Go to your repository on GitHub
2. Click **Settings** → **Secrets and variables** → **Actions**
3. Click **New repository secret**
4. Add:
   - **Name**: `OPENAI_API_KEY`
   - **Secret**: Your OpenAI API key

## Step 6: Push and Test

```bash
# Add all files
git add .

# Commit
git commit -m "Initial commit: Code Review Partner bot"

# Push to main
git branch -M main
git push -u origin main
```

## Step 7: Create a Test Pull Request

1. Create a new branch:
   ```bash
   git checkout -b test-bot
   ```

2. Make a simple change to `test_example.py`:
   ```python
   # Add this function at the end of the file
   def another_test_function:
       """This is a well-documented function."""
       return "Hello from test"
   ```

3. Commit and push:
   ```bash
   git add test_example.py
   git commit -m "Add test function for bot review"
   git push origin test-bot
   ```

4. On GitHub, create a pull request from `test-bot` to `main`

## Expected Results

Within 1-2 minutes, you should see:
1. A GitHub Actions workflow running
2. A comment on your PR from the bot
3. The comment will include:
   - Static analysis results
   - Pattern detection findings
   - AI-generated review suggestions

## Troubleshooting

### Workflow Not Triggering
- Check that the workflow file is in `.github/workflows/`
- Ensure the PR is targeting the `main` or `develop` branch
- Check the Actions tab for any errors

### Bot Not Posting Comments
- Verify `GITHUB_TOKEN` is available (it's automatic)
- Check that `OPENAI_API_KEY` secret is correctly set
- Look at workflow logs for Python errors

### OpenAI API Issues
- Ensure your API key has credits
- Check that you're using a supported model (gpt-4-turbo-preview)

## Next Steps After Testing

1. **Customize for your team**: Update `.pylintrc` and pattern checks
2. **Add more tools**: Integrate security scanners, performance analyzers
3. **Scale up**: Deploy to your main repositories
4. **Collect feedback**: Use the bot's findings to improve team practices

## Support

If you encounter issues, check:
- GitHub Actions logs
- The bot's output in `review-report.md`
- OpenAI API status at https://status.openai.com/
```

## Step 8: Create a Simple Test Script

### `test_live_setup.py`
```python
#!/usr/bin/env python3
"""Test script to verify the setup is ready for GitHub Actions."""

import os
import sys
from pathlib import Path

def check_files_exist:
    """Verify all required files are present."""
    required_files = [
        ".github/workflows/code-review-partner.yml",
        "scripts/code_review_agent.py",
        "requirements.txt",
        ".pylintrc",
        ".gitignore",
        "README.md"
    ]
    
    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists:
            missing_files.append(file_path)
    
    if missing_files:
        print("❌ Missing files:")
        for f in missing_files:
            print(f"  - {f}")
        return False
    
    print("✅ All required files present")
    return True

def check_python_script:
    """Verify the main Python script can be imported."""
    try:
        # Add scripts directory to path
        sys.path.insert(0, 'scripts')
        import code_review_agent
        print("✅ Python script imports successfully")
        return True
    except Exception as e:
        print(f"❌ Failed to import Python script: {e}")
        return False

def check_workflow_syntax:
    """Check the GitHub Actions workflow YAML syntax."""
    try:
        import yaml
        with open('.github/workflows/code-review-partner.yml', 'r') as f:
            workflow = yaml.safe_load(f)
        
        # Check required keys
        required_keys = ['name', 'on', 'jobs']
        for key in required_keys:
            if key not in workflow:
                print(f"❌ Workflow missing required key: {key}")
                return False
        
        print("✅ Workflow YAML syntax is valid")
        return True
        
    except ImportError:
        print("⚠️  PyYAML not installed, skipping YAML syntax check")
        return True
    except Exception as e:
        print(f"❌ Workflow YAML syntax error: {e}")
        return False

def main:
    """Run all checks."""
    print("🔍 Checking Code Review Partner setup...\n")
    
    checks = [
        ("File existence", check_files_exist),
        ("Python script", check_python_script),
        ("Workflow syntax", check_workflow_syntax)
    ]
    
    all_passed = True
    for check_name, check_func in checks:
        print(f"Checking: {check_name}")
        if not check_func:
            all_passed = False
        print
    
    if all_passed:
        print("🎉 All checks passed! Your setup is ready for GitHub.")
        print("\nNext steps:")
        print("1. Push to GitHub: git push origin main")
        print("2. Set OPENAI_API_KEY secret in repository settings")
        print("3. Create a test pull request")
    else:
        print("❌ Some checks failed. Please fix the issues above.")
        sys.exit(1)

if __name__ == '__main__':
    main
```

## Step 9: Quick Start Script

### `quick_start.sh`
```bash
#!/bin/bash

# Code Review Partner Quick Start
# This script helps set up the test repository

echo "🚀 Setting up Code Review Partner test repository..."

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install git first."
    exit 1
fi

# Create directory structure
echo "📁 Creating directory structure..."
mkdir -p .github/workflows
mkdir -p scripts
mkdir -p tests

# Check if we have the required files
echo "🔍 Checking for required files..."
REQUIRED_FILES=(
    "code-review-partner.yml"
    "code_review_agent.py"
    "review_history_analyzer.py"
    "requirements.txt"
    ".pylintrc"
    "test_example.py"
    "test_bot_analysis.py"
)

for file in "${REQUIRED_FILES[@]}"; do
    if [ ! -f "$file" ]; then
        echo "⚠️  Warning: $file not found in current directory"
    fi
done

echo "\n📋 Next steps:"
echo "1. Create a new repository on GitHub: https://github.com/new"
echo "2. Name it 'code-review-partner-test' (or your preferred name)"
echo "3. Run these commands:"
echo ""
echo "   git init"
echo "   git remote add origin https://github.com/YOUR_USERNAME/code-review-partner-test.git"
echo "   git add ."
echo "   git commit -m 'Initial commit: Code Review Partner bot'"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "4. Set up GitHub Secrets:"
echo "   - Go to Repository Settings → Secrets and variables → Actions"
echo "   - Add OPENAI_API_KEY with your OpenAI API key"
echo ""
echo "5. Create a test pull request to trigger the bot!"

echo "\n✅ Setup instructions complete."
```

## Step 10: Make the Scripts Executable

```bash
chmod +x quick_start.sh
chmod +x test_live_setup.py
```

## Ready for Deployment!

Your workspace now contains everything needed to:
1. **Verify** the setup is correct
2. **Deploy** to GitHub
3. **Test** the bot live
4. **Troubleshoot** any issues

The bot is production-ready and waiting for its first real pull request review!
