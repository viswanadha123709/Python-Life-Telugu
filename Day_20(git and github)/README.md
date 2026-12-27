# Git and GitHub Basics

## About This Project

This project covers the fundamentals of **Git and GitHub**, which are essential tools used in software development.

**Git** is a distributed version control system used to track changes in source code. It helps developers maintain different versions of their projects and work safely without losing previous code.

**GitHub** is a cloud-based platform that allows developers to store Git repositories online, collaborate with other developers, review code, and manage software projects.

In this project, I cover the basic Git and GitHub concepts required to manage projects professionally.

---

# 1. Introduction to Git and GitHub

### What is Git?

Git is a version control system that tracks changes made to files over time.

Using Git, we can:
- Track changes in our code.
- Restore previous versions.
- Create different branches.
- Work on multiple features independently.
- Merge changes from different branches.
- Collaborate with other developers.

### What is GitHub?

GitHub is an online platform used to host Git repositories.

Using GitHub, we can:
- Store projects online.
- Share projects with others.
- Collaborate with developers.
- Review code.
- Report bugs using Issues.
- Manage project development using Pull Requests.

### Git vs GitHub

| Git | GitHub |
|---|---|
| Version control system | Online code hosting platform |
| Works locally on our computer | Hosts repositories online |
| Tracks file changes | Stores and shares Git repositories |
| Uses commands | Provides a web interface and collaboration tools |
| Can work without internet for local operations | Requires internet for online operations |

---

# 2. Installing and Configuring Git

After installing Git, we need to configure our identity.

### Check Git Version

```bash
git --version
```

### Configure Username

```bash
git config --global user.name "Your Name"
```

### Configure Email

```bash
git config --global user.email "your-email@example.com"
```

### Check Configuration

```bash
git config --list
```

### Understand Configuration Levels

Git has three configuration levels:

| Level | Description |
|---|---|
| System | Applies to all users on the computer |
| Global | Applies to the current user |
| Local | Applies only to the current repository |

Example:

```bash
git config --local user.name "Project Name"
```

---

# 3. Creating a Git Repository

A repository is a location where Git tracks project files and their history.

### Initialize Git

```bash
git init
```

This command initializes a new Git repository in the current folder.

Git creates a hidden `.git` directory to store version control information.

### Check Repository Status

```bash
git status
```

This command tells us:
- Which files are modified.
- Which files are untracked.
- Which files are staged.
- Whether there are changes to commit.

### View Hidden Git Files

```bash
ls -a
```

On Windows Command Prompt:

```cmd
dir /a
```

---

# 4. Understanding the Git Workflow

Git mainly uses three important areas:

1. Working Directory
2. Staging Area
3. Local Repository

### Working Directory

This is where we create and modify our project files.

### Staging Area

This is where we select the changes that should be included in the next commit.

### Local Repository

This is where Git permanently records committed snapshots of our project history.

### Basic Git Workflow

```text
Working Directory
       |
       | git add
       v
Staging Area
       |
       | git commit
       v
Local Repository
       |
       | git push
       v
Remote Repository (GitHub)
```

---

# 5. Adding Files to Git

### Add a Single File

```bash
git add index.html
```

### Add Multiple Files

```bash
git add index.html style.css
```

### Add All Changes

```bash
git add .
```

This stages new, modified, and deleted files under the current directory.

### Check Staged Files

```bash
git status
```

---

# 6. Committing Changes

A commit is a saved snapshot of the staged changes in the local repository.

### Create a Commit

```bash
git commit -m "Initial commit"
```

### Good Commit Messages

```bash
git commit -m "Add login page"
git commit -m "Fix registration validation"
git commit -m "Update README documentation"
```

A good commit message should briefly explain what changed.

### View Commit History

```bash
git log
```

### Short Commit History

```bash
git log --oneline
```

### View Changes Before Committing

```bash
git diff
```

### View Staged Changes

```bash
git diff --staged
```

---

# 7. Connecting Git with GitHub

To store our local project on GitHub, we need to connect the local repository to a remote repository.

### Step 1: Create a Repository on GitHub

1. Open GitHub.
2. Click New Repository.
3. Enter your repository name.
4. Select Public or Private.
5. Create the repository.

### Step 2: Add Remote Repository

```bash
git remote add origin https://github.com/username/repository-name.git
```

Here:
- `remote` manages remote repository connections.
- `add` creates a new remote connection.
- `origin` is the conventional name for the remote.
- The URL identifies your GitHub repository.

### Step 3: Check Remote URL

```bash
git remote -v
```

### Step 4: Push Code to GitHub

```bash
git branch -M main
git push -u origin main
```

The `-u` option sets the upstream branch, making future pushes easier.

---

# 8. Important Git Commands

### Push Changes

```bash
git push
```

Uploads local commits to the remote repository.

### Pull Changes

```bash
git pull
```

Fetches remote changes and integrates them into the current branch.

### Fetch Changes

```bash
git fetch
```

Downloads remote changes without automatically merging them into the current branch.

### Clone Repository

```bash
git clone https://github.com/username/repository-name.git
```

Downloads a remote repository to your computer, including its Git history.

### Check Current Branch

```bash
git branch
```

### View All Branches

```bash
git branch -a
```

---

# 9. Working with Branches

A branch allows us to work on different features without directly modifying the main development branch.

For example, we can create:
- `main` – Main project code.
- `login` – Login feature.
- `signup` – Registration feature.
- `dashboard` – Dashboard development.

### Create a Branch

```bash
git branch login
```

### Switch to a Branch

```bash
git switch login
```

### Create and Switch to a Branch

```bash
git switch -c login
```

### List Branches

```bash
git branch
```

### Merge Branches

First, switch to the branch where you want the changes to be merged.

```bash
git switch main
```

Then merge the feature branch:

```bash
git merge login
```

### Delete a Branch

```bash
git branch -d login
```

### Delete a Remote Branch

```bash
git push origin --delete login
```

---

# 10. Understanding Merge Conflicts

A merge conflict occurs when Git cannot automatically combine changes from different branches.

This commonly happens when two branches modify the same part of a file.

### Example Conflict

```text
<<<<<<< HEAD
print("Hello World")
=======
print("Welcome to Python")
>>>>>>> login
```

### How to Resolve a Conflict

1. Open the file containing the conflict.
2. Understand both changes.
3. Decide which changes to keep.
4. Remove the conflict markers.
5. Save the file.
6. Stage the resolved file.
7. Commit the changes.

```bash
git add .
git commit -m "Resolve merge conflict"
```

---

# 11. Undoing Changes in Git

Sometimes we make mistakes and need to undo them.

### Discard Unstaged Changes in a File

```bash
git restore index.html
```

Restores the file to its last committed state, discarding unstaged modifications.

### Unstage a File

```bash
git restore --staged index.html
```

Removes the file from the staging area without deleting its working-directory changes.

### Undo the Last Commit but Keep Changes Staged

```bash
git reset --soft HEAD~1
```

### Undo the Last Commit and Keep Changes Unstaged

```bash
git reset HEAD~1
```

### Revert a Commit

```bash
git revert commit-id
```

Creates a new commit that reverses the changes introduced by the specified commit.

**Important:** Be careful with `git reset --hard` because it can permanently discard uncommitted changes. Avoid rewriting shared commit history unless you understand the consequences.

---

# 12. Understanding .gitignore

`.gitignore` tells Git which untracked files and directories it should ignore.

For example, we should not upload:
- Python virtual environments.
- Cache files.
- Secret API keys.
- Local environment files.
- Unnecessary temporary files.

### Example .gitignore

```gitignore
# Python
__pycache__/
*.pyc

# Virtual Environment
venv/
env/

# Environment Variables
.env

# VS Code
.vscode/

# Node Modules
node_modules/

# Build Files
dist/
build/
```

**Important:** `.gitignore` does not automatically stop tracking files that Git already tracks. If a file is already tracked, you need to remove it from Git's index separately.

---

# 13. Forking and Pull Requests

These are important GitHub collaboration features.

### What is Fork?

Fork creates your own GitHub copy of another user's repository.

It is useful when you want to contribute to someone else's project without having direct write access.

### What is Pull Request?

A Pull Request (PR) is a request to merge changes from one branch or repository into another.

### Basic Pull Request Workflow

1. Find someone else's GitHub repository.
2. Fork the repository.
3. Clone your fork.
4. Create a new branch.
5. Make changes.
6. Commit your changes.
7. Push the branch to your fork.
8. Open a Pull Request.
9. Wait for review and feedback.

---

# 14. Other Important Git Commands

| Command | Purpose |
|---|---|
| `git status` | Check current repository status |
| `git init` | Initialize a repository |
| `git add .` | Stage changes |
| `git commit -m "message"` | Save a commit |
| `git log` | View commit history |
| `git diff` | View unstaged changes |
| `git diff --staged` | View staged changes |
| `git push` | Upload commits |
| `git pull` | Fetch and integrate changes |
| `git fetch` | Download remote updates |
| `git clone URL` | Clone a repository |
| `git branch` | List branches |
| `git switch branch` | Switch branches |
| `git merge branch` | Merge a branch |
| `git stash` | Temporarily save working changes |
| `git stash pop` | Restore stashed changes |
| `git remote -v` | View remote repositories |
| `git show` | View commit details |
| `git rm filename` | Remove a tracked file |
| `git mv old new` | Rename or move a tracked file |

---

# 15. Git Stash

Git stash temporarily saves changes in your working directory so you can switch branches without committing incomplete work.

### Save Changes

```bash
git stash
```

### View Stashed Changes

```bash
git stash list
```

### Restore Latest Stash and Remove It from the Stash List

```bash
git stash pop
```

### Restore Latest Stash Without Removing It

```bash
git stash apply
```

---

# 16. GitHub Features

GitHub provides several features beyond storing repositories.

### 1. README.md

A README file explains:
- Project purpose.
- Features.
- Technologies used.
- Project structure.
- Instructions and documentation.

### 2. Issues

Issues are used to:
- Report bugs.
- Suggest new features.
- Track tasks.
- Discuss project improvements.

### 3. Pull Requests

Used to review and merge code changes.

### 4. GitHub Actions

Used to automate tasks such as:
- Running tests.
- Checking code quality.
- Building applications.
- Deploying applications.

### 5. Releases

Used to publish specific versions of a project.

### 6. Projects

Used to organize tasks and track development progress.

---

# 17. Understanding GitHub Authentication

When connecting your local Git repository to GitHub, authentication is required for operations such as pushing code.

Common authentication methods include:

- HTTPS with Personal Access Tokens.
- SSH keys.
- Git Credential Manager.

**Important:** Never share your Personal Access Token, SSH private key, passwords, or API keys. Do not commit these secrets to GitHub.

---

# 18. Practical Git Workflow

Consider a simple Python project.

### Step 1: Create a Project Folder

```bash
mkdir python-project
cd python-project
```

### Step 2: Initialize Git

```bash
git init
```

### Step 3: Create a Python File

```python
print("Hello, Git and GitHub!")
```

Save it as `main.py`.

### Step 4: Check Status

```bash
git status
```

### Step 5: Stage the File

```bash
git add .
```

### Step 6: Commit the File

```bash
git commit -m "Add initial Python file"
```

### Step 7: Create a GitHub Repository

Create an empty repository on GitHub.

### Step 8: Connect the Remote

```bash
git remote add origin https://github.com/username/python-project.git
```

### Step 9: Push the Code

```bash
git branch -M main
git push -u origin main
```

### Step 10: Make Another Change

Modify `main.py` and save it.

### Step 11: Push the New Changes

```bash
git add .
git commit -m "Update Python file"
git push
```

Now your latest changes are available on GitHub.

---

# 19. Recommended Learning Order

Learn Git and GitHub in this order:

1. Understand Git and GitHub.
2. Configure Git.
3. Initialize repositories.
4. Understand the working directory and staging area.
5. Learn `git add` and `git commit`.
6. Understand commit history.
7. Connect local repositories to GitHub.
8. Learn `git push`, `git pull`, and `git fetch`.
9. Learn cloning.
10. Understand branches.
11. Practice merging.
12. Understand merge conflicts.
13. Learn undo commands.
14. Understand `.gitignore`.
15. Learn forking and Pull Requests.
16. Explore GitHub Issues and Actions.

---

# 20. Learning Outcome

After completing this project, I understood how to:

- Understand version control and its importance.
- Track changes in software projects using Git.
- Create and manage local repositories.
- Stage and commit code changes.
- Connect local repositories to GitHub.
- Push and pull changes between local and remote repositories.
- Clone existing repositories.
- Create and manage branches.
- Merge branches and resolve conflicts.
- Undo unwanted changes.
- Use `.gitignore` to exclude unnecessary files.
- Collaborate with other developers using Pull Requests.
- Manage software projects using GitHub features.

---

## Conclusion

Git and GitHub are essential tools for every software engineer.

Git helps manage code versions, while GitHub makes it easier to store, share, review, and collaborate on projects.

Understanding these tools is important when working on individual projects, team projects, internships, and professional software development.

**My goal:** To use Git and GitHub confidently in all my software development projects.
