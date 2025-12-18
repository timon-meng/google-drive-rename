# Pushing to GitHub - Instructions

## Step 1: Create a New Repository on GitHub

1. Go to [GitHub](https://github.com) and sign in
2. Click the "+" icon in the top right corner
3. Select "New repository"
4. Fill in the repository details:
   - **Repository name**: `google-drive-rename` (or your preferred name)
   - **Description**: "GUI tool to rename files between folders with character mapping support"
   - **Visibility**: Choose Public or Private
   - **DO NOT** initialize with README, .gitignore, or license (we already have these)
5. Click "Create repository"

## Step 2: Push Your Code

After creating the repository, GitHub will show you commands. Use these commands:

```bash
# Add the remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/google-drive-rename.git

# Or if you prefer SSH:
# git remote add origin git@github.com:YOUR_USERNAME/google-drive-rename.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Alternative: Using GitHub CLI

If you have GitHub CLI installed:

```bash
gh repo create google-drive-rename --public --source=. --remote=origin --push
```

## Verify

After pushing, visit your repository on GitHub to verify all files are there.

