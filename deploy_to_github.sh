#!/bin/bash
# Code Review Partner Bot - Deployment Script
# Run this script to deploy the bot to a new GitHub repository

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}🚀 Code Review Partner Bot - GitHub Deployment${NC}"
echo -e "${BLUE}============================================${NC}"
echo

# Step 1: Check if git is installed
if ! command -v git &> /dev/null; then
    echo -e "${RED}❌ Git is not installed. Please install git first.${NC}"
    echo "For Ubuntu/Debian: sudo apt-get install git"
    echo "For macOS: brew install git"
    exit 1
fi

echo -e "${GREEN}✅ Git is installed${NC}"

# Step 2: Check if we're in a git repository
if [ ! -d ".git" ]; then
    echo -e "${YELLOW}⚠️  Not in a git repository. Initializing...${NC}"
    git init
    echo -e "${GREEN}✅ Git repository initialized${NC}"
fi

# Step 3: Add all files
echo -e "${BLUE}📁 Adding files to git...${NC}"
git add .

echo -e "${GREEN}✅ Files added to staging${NC}"

# Step 4: Commit
echo -e "${BLUE}💾 Committing changes...${NC}"
git commit -m "Add Code Review Partner bot with complete setup"

echo -e "${GREEN}✅ Changes committed${NC}"

# Step 5: Instructions for creating GitHub repository
echo -e "\n${BLUE}📋 NEXT STEPS:${NC}"
echo -e "${YELLOW}1. Create a new repository on GitHub:${NC}"
echo "   - Go to https://github.com/new"
echo "   - Repository name: code-review-partner-bot (or your preferred name)"
echo "   - Choose Public (recommended for testing)"
echo "   - DO NOT initialize with README, .gitignore, or license"
echo

echo -e "${YELLOW}2. After creating the repository, run these commands:${NC}"
echo "   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo

echo -e "${YELLOW}3. Set up GitHub Secrets:${NC}"
echo "   - Go to your repository on GitHub"
echo "   - Settings → Secrets and variables → Actions"
echo "   - Click 'New repository secret'"
echo "   - Name: OPENAI_API_KEY"
echo "   - Value: Your OpenAI API key"
echo "   - Click 'Add secret'"
echo

echo -e "${YELLOW}4. Test the bot:${NC}"
echo "   - Create a new branch: git checkout -b test-branch"
echo "   - Make some changes to test_example.py"
echo "   - Commit and push: git push origin test-branch"
echo "   - Go to GitHub and create a Pull Request from test-branch to main"
echo "   - The bot will automatically run and post a review!"
echo

echo -e "${GREEN}🎉 Your Code Review Partner bot is ready to deploy!${NC}"
echo -e "${BLUE}Need help? Check setup_test_repo.md for detailed instructions.${NC}"
