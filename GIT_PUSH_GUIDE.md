# 🚀 Git Push Guide for HashCrack

## Step-by-Step Instructions

### Step 1: Clean Up Unwanted Files

```bash
# Delete old/unwanted files
rm check_ids.py
rm hashcat_replica.py
rm home.html
rm PROJECT_STATUS.md
rm GIT_PUSH_GUIDE.md

# Delete spec directory (optional)
rm -rf .kiro
```

### Step 2: Initialize Git (if not already done)

```bash
# Check if git is already initialized
git status

# If you see "not a git repository", initialize it:
git init
```

### Step 3: Configure Git (First Time Only)

```bash
# Set your name and email (if not already set)
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### Step 4: Add All Files

```bash
# Add all files to staging
git add .

# Check what will be committed
git status
```

### Step 5: Commit Your Changes

```bash
git commit -m "Initial commit: HashCrack - Hash cracking tool with CARDS algorithm

- 11 hashing algorithms (MD5, SHA family, BLAKE2, SHA3, CARDS)
- Dictionary attack implementation
- 3 bundled wordlists (top1000, extended, numeric)
- Dark terminal theme UI
- Comprehensive test suite (39 tests)
- CARDS custom algorithm with prime factorization and pi-digit mixing"
```

### Step 6: Add Remote Repository

```bash
# Add your GitHub repository as remote
git remote add origin https://github.com/fmd-sharuk/hashcat_replica.git

# Verify remote was added
git remote -v
```

### Step 7: Push to GitHub

```bash
# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

### If You Get an Error About Existing Content

If GitHub repository already has files (README, LICENSE), you'll need to pull first:

```bash
# Pull existing content
git pull origin main --allow-unrelated-histories

# Then push
git push -u origin main
```

## 🔧 Troubleshooting

### Error: "remote origin already exists"

```bash
# Remove existing remote
git remote remove origin

# Add it again
git remote add origin https://github.com/fmd-sharuk/hashcat_replica.git
```

### Error: "failed to push some refs"

```bash
# Force push (use with caution!)
git push -u origin main --force
```

### Error: Authentication Failed

You may need to use a Personal Access Token instead of password:

1. Go to GitHub → Settings → Developer settings → Personal access tokens
2. Generate new token with "repo" permissions
3. Use token as password when pushing

Or use SSH:

```bash
# Change remote to SSH
git remote set-url origin git@github.com:fmd-sharuk/hashcat_replica.git
```

## ✅ Verify Success

After pushing, visit:
https://github.com/fmd-sharuk/hashcat_replica

You should see all your files!

## 📝 Future Updates

After making changes:

```bash
# Add changed files
git add .

# Commit with message
git commit -m "Description of changes"

# Push
git push
```

## 🎯 Quick Command Summary

```bash
# Complete workflow
rm check_ids.py hashcat_replica.py home.html PROJECT_STATUS.md GIT_PUSH_GUIDE.md
rm -rf .kiro
git init
git add .
git commit -m "Initial commit: HashCrack with CARDS algorithm"
git remote add origin https://github.com/fmd-sharuk/hashcat_replica.git
git branch -M main
git push -u origin main
```

---

**Good luck! 🚀**
