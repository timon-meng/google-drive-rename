#!/bin/bash

# Script to help push the repository to GitHub
# Usage: ./push_to_github.sh [repository-name]

set -e

REPO_NAME=${1:-"google-drive-rename"}

echo "=== Pushing to GitHub ==="
echo ""

# Check if GitHub CLI is installed
if command -v gh &> /dev/null; then
    echo "GitHub CLI detected. Using 'gh' to create repository..."
    echo ""
    
    # Check if already logged in
    if gh auth status &> /dev/null; then
        echo "Creating repository: $REPO_NAME"
        gh repo create "$REPO_NAME" --public --source=. --remote=origin --push
        echo ""
        echo "✅ Repository created and pushed successfully!"
        echo "Visit: https://github.com/$(gh api user --jq .login)/$REPO_NAME"
    else
        echo "Please login to GitHub CLI first:"
        echo "  gh auth login"
        exit 1
    fi
else
    echo "GitHub CLI not found. Using manual method..."
    echo ""
    echo "Please follow these steps:"
    echo ""
    echo "1. Create a new repository on GitHub:"
    echo "   https://github.com/new"
    echo ""
    echo "2. Name it: $REPO_NAME"
    echo "   (or choose your own name)"
    echo ""
    echo "3. DO NOT initialize with README, .gitignore, or license"
    echo ""
    echo "4. After creating, run these commands:"
    echo ""
    echo "   git remote add origin https://github.com/YOUR_USERNAME/$REPO_NAME.git"
    echo "   git branch -M main"
    echo "   git push -u origin main"
    echo ""
    echo "   (Replace YOUR_USERNAME with your GitHub username)"
    echo ""
fi

