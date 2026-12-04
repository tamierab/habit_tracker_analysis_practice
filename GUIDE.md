# Beginner's Guide: What Happened in This Repo

This explains the Git and GitHub steps used to build this project, so you can repeat them yourself.

## Key words

- **Git**: a tool on your computer that records snapshots of your files over time.
- **GitHub**: a website that stores a copy of your Git project online.
- **Repository (repo)**: a project folder that Git is tracking.
- **Commit**: one saved snapshot, with a short message describing the change.
- **Clone**: download a copy of a repo from GitHub to your computer.
- **Push**: upload your new commits to GitHub.
- **Pull**: download new commits from GitHub.

## The steps used here

1. **Clone the empty repo**
   `git clone https://github.com/tamierab/project_1`
2. **Create a file** (for example `habits.csv`).
3. **Stage it**: choose what goes in the next snapshot.
   `git add habits.csv`
4. **Commit it**: save the snapshot with a message.
   `git commit -m "Add sample habit data"`
5. Repeat steps 2-4 for each file (`analyze_habits.py`, `README.md`, this guide). One small commit per logical change keeps the history readable.
6. **Push** everything to GitHub.
   `git push origin main`

## The 5 commands you will use most

| Command | What it does |
|---|---|
| `git status` | Shows which files changed |
| `git add <file>` | Stages a file for the next commit |
| `git commit -m "message"` | Saves a snapshot |
| `git log --oneline` | Shows the history of commits |
| `git push` | Uploads commits to GitHub |

## Doing it yourself later

You can also do this entirely on the GitHub website: open your repo, click **Add file > Create new file** or **Upload files**, write a message, and click **Commit changes**. That is also a real commit.

## Making the repo public

When you are ready for others to see it: repo page > **Settings** > scroll to the bottom **Danger Zone** > **Change visibility** > **Make public**. Check first that nothing private (passwords, tokens, personal data) is in the files.

## Good habits

- Write commit messages that say what changed ("Add README"), not "stuff".
- Commit small and often.
- Never commit passwords or access tokens.

## What to learn next in December

- Branches: `git branch`, `git checkout -b`, `git merge`
- Pull requests on GitHub
- Fixing mistakes with `git restore` and `git revert`
- Free resource: the "Git and GitHub for Beginners" tutorials at docs.github.com
