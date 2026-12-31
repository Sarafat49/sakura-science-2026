# Contributing Guide — Sakura Science 2026 Smart Lock Team

Welcome! All 6 team members work in this repository using **separate task branches**, **Pull Requests (PRs)**, **AI + peer verification**, and **incremental daily merges into `main`**.

For the full role allocation, 6-day Gantt schedule, and accountability policy, see:
[`docs/Smart_Lock_Team_Charter_and_Schedule.pdf`](docs/Smart_Lock_Team_Charter_and_Schedule.pdf)

---

## Branch Naming Convention

| Task ID | Owner | Topic | Branch Name |
| --- | --- | --- | --- |
| A | Sarafat | Smart Contract | `task-a-smart-contract` |
| B | Ridwan | Fast Command Sending | `task-b-fast-command` |
| C | Shahria | Raspberry Pi Program | `task-c-raspberry-pi` |
| D | Tanusree | Blockchain Record | `task-d-blockchain-record` |
| E | Alwandhiya | Wallet Login | `task-e-wallet-login` |
| F | Farah | Testing & Measurement | `task-f-testing` |

---

## Step-by-Step Git Workflow (Copy-Paste Ready)

### 1. First-Time Setup (Clone the Repository)
```sh
git clone https://github.com/Sarafat49/sakura-science-2026.git
cd sakura-science-2026
```

### 2. Always Sync `main` Before Starting
```sh
git checkout main
git pull origin main
```

### 3. Create Your Task Branch
Replace `<your-branch-name>` with your branch from the table above (e.g., `task-b-fast-command`).
```sh
git checkout -b <your-branch-name>
```

### 4. Make Your Changes, Check Status, Commit & Push
```sh
git status
# Inspect changed files — make sure NO .env, keys, or node_modules/ appear!
git add <changed-files>
git commit -m "Task X: short summary of what changed"
git push -u origin <your-branch-name>
```

### 5. Open a Pull Request (PR) on GitHub
1. Open the repository on GitHub and click **Compare & pull request** for your branch.
2. Fill out the PR template (Task ID, `Closes #<issue-number>`, summary, and test output/screenshot).
3. Wait for the automated **`ci-guard`** check to turn green.
4. Wait for **AI agent code review + 1 quick human sanity check**.
5. Once approved, the repo lead merges your PR into `main` and notifies the next teammate so everyone can pull the latest changes.

### Updating Your Branch After Someone Else Merges
```sh
git checkout main
git pull origin main
git checkout <your-branch-name>
git merge main
```

---

## Strict Security Rules (Mandatory)

- **Never push directly to `main`.** Always use a feature/task branch and open a Pull Request.
- **Never commit `.env` files, private keys, API tokens, `.pem`/`.key` files, or `node_modules/`.** Only `.env.example` placeholder files are tracked in Git.
- Copy each component's `.env.example` to `.env` **locally** on your own machine when running/testing.
- Keep your changes focused strictly on your assigned task to minimize merge conflicts.
- If a secret is ever pushed by mistake, notify the group **immediately**—removing it in a later commit does not erase it from Git history.
- If you hit a blocker or expect a delay, inform the group **before** your deadline expires.
