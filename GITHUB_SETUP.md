# GitHub Upload Guide 📤

Follow these steps to upload your Subdomain Finder tool to GitHub.

## Prerequisites

- GitHub account (free at https://github.com)
- Git installed on your Linux system
- Terminal/SSH access

## Step 1: Install Git (if not already installed)

```bash
# Ubuntu/Debian
sudo apt update
sudo apt install git

# CentOS/RHEL
sudo yum install git

# Fedora
sudo dnf install git
```

## Step 2: Configure Git

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

## Step 3: Create a New Repository on GitHub

1. Go to https://github.com/new
2. Fill in the repository details:
   - **Repository name**: `subdomain-finder`
   - **Description**: `A fast and efficient subdomain discovery tool for Linux`
   - **Public/Private**: Public (for sharing)
   - **Initialize repository**: Leave unchecked (you'll push local files)
   - Click "Create repository"

## Step 4: Initialize Local Repository

Navigate to your project directory:

```bash
cd /path/to/subdomain-finder
```

Initialize Git:

```bash
git init
```

## Step 5: Add All Files

```bash
git add .
```

Verify files are staged:

```bash
git status
```

You should see all your files listed in green.

## Step 6: Create Initial Commit

```bash
git commit -m "Initial commit: Add subdomain finder tool"
```

## Step 7: Add Remote Repository

Replace `yourusername` with your GitHub username:

```bash
git remote add origin https://github.com/yourusername/subdomain-finder.git
```

## Step 8: Push to GitHub

```bash
# For main branch (modern default)
git branch -M main
git push -u origin main

# Or if you have master branch
git push -u origin master
```

### If prompted for authentication:

**Using HTTPS** (easiest for beginners):
- Enter your GitHub username when prompted
- Use a Personal Access Token as password (not your GitHub password)
  - Create token at: https://github.com/settings/tokens
  - Select `repo` permission scope

**Using SSH** (more secure):
- Generate SSH key: `ssh-keygen -t ed25519 -C "your.email@example.com"`
- Add key to GitHub: https://github.com/settings/keys
- Use SSH URL: `git@github.com:yourusername/subdomain-finder.git`

## Step 9: Verify Upload

1. Visit: `https://github.com/yourusername/subdomain-finder`
2. Confirm all files are visible
3. Check that README.md renders properly

## Step 10: Update Repository Settings (Optional)

### Add Topics (Tags)
1. Go to your repository page
2. Click the gear icon next to "About"
3. Add topics: `security`, `subdomain-finder`, `penetration-testing`, `dns`, `linux`

### Add a GitHub Pages (Optional)
1. Go to Settings → Pages
2. Set source to `main` branch
3. Your README will be available at `https://yourusername.github.io/subdomain-finder`

## Future Updates

When you make changes locally:

```bash
# Check what changed
git status

# Stage changes
git add .

# Commit with message
git commit -m "Fix: Description of changes"

# Push to GitHub
git push
```

## Common Commands

```bash
# Clone repository on another machine
git clone https://github.com/yourusername/subdomain-finder.git

# Check commit history
git log

# View recent changes
git diff

# Check current status
git status

# Create a new branch
git checkout -b feature-name

# Switch branches
git checkout branch-name

# Merge branch
git merge branch-name
```

## Create Releases

Package versions for users to download:

```bash
git tag -a v1.0.0 -m "Version 1.0.0 - Initial Release"
git push origin v1.0.0
```

Then on GitHub:
1. Go to "Releases"
2. "Create a new release"
3. Select your tag
4. Add release notes
5. Publish

## Troubleshooting

### "fatal: not a git repository"
```bash
git init
```

### "fatal: remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/yourusername/subdomain-finder.git
```

### "Everything up-to-date" but files not on GitHub
1. Check: `git log` (should show your commit)
2. Check remote: `git remote -v`
3. Push again: `git push -u origin main`

### Authentication issues
```bash
# Test connection
ssh -T git@github.com

# Or for HTTPS
git credential-osxkeychain erase
host=github.com
```

## Useful GitHub Features

### README Badge
Add to top of README.md:

```markdown
![GitHub license](https://img.shields.io/github/license/yourusername/subdomain-finder)
![Python version](https://img.shields.io/badge/python-3.6%2B-blue)
![GitHub stars](https://img.shields.io/github/stars/yourusername/subdomain-finder)
![GitHub forks](https://img.shields.io/github/forks/yourusername/subdomain-finder)
```

### Enable Issues and Discussions
1. Settings → Features
2. Enable "Issues"
3. Enable "Discussions"

### Add CI/CD (GitHub Actions)
Create `.github/workflows/python-app.yml` for automated testing

### License Badge
```markdown
[![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
```

## Share Your Tool! 📢

Once uploaded, share your tool:

- Tweet about it with hashtags: `#cybersecurity #pentest #tools`
- Submit to awesome lists: https://github.com/sindresorhus/awesome
- Post in relevant subreddits: r/learnprogramming, r/cybersecurity
- Share in security forums and communities

---

**Questions?** Check GitHub's Help Documentation: https://docs.github.com/

**Happy sharing! 🚀**
