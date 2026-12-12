# AIM SMART Study Hub — User Guide

> **Maintainer's guide.** This file is for the site owner. Students should use the live site: https://aimsmart123.github.io/study-hub/

A static study-materials website hosted on GitHub Pages. HTML chapter files are placed into a folder tree (`Board/Class/Subject/Book/Chapter/`) and the site is regenerated and deployed automatically on every `git push`.

- **Live site:** https://aimsmart123.github.io/study-hub/
- **Repository:** https://github.com/aimsmart123/study-hub

## Contents

1. [What this project does](#1-what-this-project-does)
2. [Folder structure and naming rules](#2-folder-structure-and-naming-rules)
3. [One-time setup (first time only)](#3-one-time-setup-first-time-only)
4. [Clone the project on a new laptop](#4-clone-the-project-on-a-new-laptop)
5. [Adding study material (the everyday workflow)](#5-adding-study-material-the-everyday-workflow)
6. [Adding password protection to a new class](#6-adding-password-protection-to-a-new-class)
7. [Working on two laptops](#7-working-on-two-laptops)
8. [Renaming a folder (fixing a space or typo)](#8-renaming-a-folder-fixing-a-space-or-typo)
9. [Daily/periodic maintenance checks](#9-dailyperiodic-maintenance-checks)
10. [Troubleshooting](#10-troubleshooting)
11. [Secrets reference](#11-secrets-reference)
12. [What NOT to do](#12-what-not-to-do)
13. [If a future assistant or collaborator takes over](#13-if-a-future-assistant-or-collaborator-takes-over)

---

## 1. What this project does

- A Python script (`generate_index.py`) scans the folder tree and creates a professional `index.html` at every level (homepage, Board, Class, Subject, Book, Chapter).
- A GitHub Actions workflow (`.github/workflows/deploy.yml`) runs the script on GitHub's servers every time you push, then publishes the result to GitHub Pages.
- Class-level pages are password-protected using StatiCrypt, with each class's password stored as a GitHub Secret.

You never edit `index.html` by hand — it is regenerated on every push.

---

## 2. Folder structure and naming rules

```
study-hub/
├── CBSE/
│   └── Class-10/
│       └── Science/
│           └── NCERT/
│               └── Ch-9-Light-Reflection-and-Refraction/
│                   ├── sci_ch9_notes.html
│                   └── sci_ch9_practice.html
├── ICSE/
│   └── Class-9/
│       └── Chemistry/
│           └── ICSE-cl9-Chem-Ch7-StudyOfGasLaws/
│               └── cl9_icse_chem_ch7.html
├── generate_index.py
├── .github/workflows/deploy.yml
├── index.html          ← generated, do not edit
└── README.md
```

**Naming rules (important):**

| Level | Rule | Example |
|---|---|---|
| Board | No spaces, title case | `CBSE`, `ICSE` |
| Class | No spaces, hyphen | `Class-9`, `Class-10`, `Class-12` |
| Subject | No spaces, title case | `Science`, `Mathematics`, `Chemistry` |
| Book | No spaces, title case or hyphenated | `NCERT`, `RS-Aggarwal`, `Lakhmir-Singh` |
| Chapter | No spaces, hyphens between words | `Ch-9-Light-Reflection`, `Ch-2-Acids-Bases-Salts` |
| HTML files | Underscores OK, no spaces | `sci_ch9_notes.html`, `cl9_icse_chem_ch7.html` |

**Never use spaces in folder names.** Spaces break URLs, scripts, and password protection. If you ever need to rename a folder, use `git mv "Old Name" "New-Name"` (see section 8).

---

## 3. One-time setup (first time only)

### 3.1 Install Git and GitHub CLI (Linux)

```bash
sudo apt update
sudo apt install git -y
```

GitHub CLI install (copy all lines as one block):

```bash
(type -p wget >/dev/null || (sudo apt update && sudo apt-get install wget -y)) \
&& sudo mkdir -p -m 755 /etc/apt/keyrings \
&& wget -qO- https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo tee /etc/apt/keyrings/githubcli-archive-keyring.gpg > /dev/null \
&& sudo chmod go+r /etc/apt/keyrings/githubcli-archive-keyring.gpg \
&& echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null \
&& sudo apt update \
&& sudo apt install gh -y
```

Verify:

```bash
git --version
gh --version
```

### 3.2 Configure Git identity (one time per laptop)

```bash
git config --global user.name "Manish"
git config --global user.email "your-github-email@example.com"
```

Use the same email as your GitHub account (or the private `12345678+aimsmart123@users.noreply.github.com` alias from GitHub → Settings → Emails).

### 3.3 Login to GitHub CLI (one time per laptop)

```bash
gh auth login
```

Choose: **GitHub.com** → **HTTPS** → **Yes** (authenticate Git) → **Login with a web browser** → copy code → paste in browser → authorize.

Then link `gh` to Git's credentials:

```bash
gh auth setup-git
```

Verify:

```bash
gh auth status
```

### 3.4 (Optional) Install Python and Node for local preview

```bash
sudo apt install python3 nodejs npm -y
```

You only need Python if you want to regenerate the site locally to preview it. The live site works without any local tools.

---

## 4. Clone the project on a new laptop

```bash
mkdir -p ~/Projects/RepoGit
cd ~/Projects/RepoGit
gh repo clone aimsmart123/study-hub
cd study-hub
```

Or with plain Git:

```bash
git clone https://github.com/aimsmart123/study-hub.git
```

Verify:

```bash
git remote -v          # should show origin https://github.com/aimsmart123/study-hub.git
git log --oneline -3   # recent commits
```

---

## 5. Adding study material (the everyday workflow)

### 5.1 Pull before you start (always)

```bash
cd ~/Projects/RepoGit/study-hub
git pull
```

### 5.2 Drop your HTML files into the correct folder

Following the naming rules in section 2. Example — adding Chapter 10 for CBSE Class-10 Science (NCERT):

```
CBSE/Class-10/Science/NCERT/Ch-10-Human-Eye/
    └── sci_ch10_human_eye.html
```

If the folder doesn't exist, create it:

```bash
mkdir -p "CBSE/Class-10/Science/NCERT/Ch-10-Human-Eye"
```

### 5.3 (Optional) Regenerate locally to preview

```bash
python3 generate_index.py
```

This rewrites every `index.html` with the new folder included. Open `index.html` in a browser to preview.

### 5.4 Stage, commit, push

```bash
git add .
git commit -m "add Ch-10 Human Eye to Class 10 Science"
git push
```

### 5.5 Wait for the green ✅

Open https://github.com/aimsmart123/study-hub/actions and wait 1–2 minutes for the latest run to turn green. When it does, the live site is updated.

### 5.6 Tell students

Send the same URL as before: `https://aimsmart123.github.io/study-hub/CBSE/Class-10/`
They may need to re-enter the password. New chapters appear automatically.

---

## 6. Adding password protection to a new class

### 6.1 Create the GitHub Secret

Browser: https://github.com/aimsmart123/study-hub/settings/secrets/actions → **New repository secret**.

- **Name:** `CLASS12_PASSWORD` (convention: `CLASS<NN>_PASSWORD`; `ICSE<N>_PASSWORD` for ICSE classes)
- **Value:** 16+ characters, mixed letters/numbers/symbols.
- **Write it down** — you cannot retrieve it later.

### 6.2 Add a StatiCrypt step to `deploy.yml`

Open `.github/workflows/deploy.yml` and add a new step after the existing StatiCrypt steps. Keep the two-step structure (a missing `- name:` line causes "env is already defined" errors).

```yaml
      - name: Encrypt CBSE Class-12 index with StatiCrypt
        env:
          CLASS12_PASSWORD: ${{ secrets.CLASS12_PASSWORD }}
        run: |
          npx --yes staticrypt CBSE/Class-12/index.html \
            -p "$CLASS12_PASSWORD" \
            -d CBSE/Class-12 \
            --remember 0 \
            --short \
            --template-title "AIM SMART – Enter Password" \
            --template-instructions "Enter the password given by your teacher" \
            --template-button "Unlock"
```

Verify the YAML parses:

```bash
python3 -c "import yaml; yaml.safe_load(open('.github/workflows/deploy.yml')); print('YAML OK')"
```

### 6.3 Commit and push

```bash
git add .github/workflows/deploy.yml
git commit -m "add password protection for CBSE Class-12"
git push
```

After the green ✅, open `https://aimsmart123.github.io/study-hub/CBSE/Class-12/` — the password prompt should appear.

---

## 7. Working on two laptops

The rule on **any** laptop, **every** session:

1. **Before starting:** `git pull`
2. **After changes:** `git add .` → `git commit -m "…"` → `git push`
3. **On the other laptop:** `git pull` before your next session

`git pull` automatically updates `generate_index.py` and `deploy.yml` if they were changed on the other laptop. Nothing to copy manually.

If `git push` fails with `non-fast-forward`, the other laptop pushed something newer — run `git pull`, then push again.

If `git push` asks for a username/password:
- `Username: aimsmart123`
- `Password: <Personal Access Token>` (not your GitHub account password)
- Or run `gh auth setup-git` to make `gh` handle it automatically.

---

## 8. Renaming a folder (fixing a space or typo)

```bash
git mv "CBSE/Class 10" "CBSE/Class-10"
python3 generate_index.py
git add .
git commit -m "rename Class 10 to Class-10"
git push
```

Remember to update any StatiCrypt paths in `deploy.yml` if you rename a password-protected class folder.

---

## 9. Daily/periodic maintenance checks

Once a month, or after adding a lot of material:

1. Open https://github.com/aimsmart123/study-hub/actions — no recent red ❌.
2. Open https://aimsmart123.github.io/study-hub/ — homepage loads, board cards show.
3. Click through one deep path (Board → Class → Subject → Book → Chapter) and confirm navigation and password work.
4. Optionally check for outdated secrets: Settings → Secrets, remove unused ones.

---

## 10. Troubleshooting

### `ERR_FILE_NOT_FOUND` when clicking links locally (file://)

Cause: browsers (especially Brave) block `..` outside the folder when opening local `file://` pages. Not a bug. Test over HTTP instead:

```bash
cd ~/Projects/RepoGit/study-hub
python3 -m http.server 8000
```

Open `http://localhost:8000/CBSE/Class-10/index.html`. Stop with `Ctrl+C`.

### `Username for 'https://github.com':` on push

`gh` credential helper isn't wired up. Run:

```bash
gh auth setup-git
git push
```

If that still fails, use a Personal Access Token (create at https://github.com/settings/tokens, scope `repo`) as the password.

### `gh auth status` says "token invalid"

```bash
gh auth login
gh auth setup-git
```

### Workflow fails: `Ensure GitHub Pages has been enabled`

Check: Settings → Pages → Source = **GitHub Actions**. Then trigger a fresh run:

```bash
git commit --allow-empty -m "retrigger deploy"
git push
```

### Workflow fails: `Invalid workflow file … 'env' is already defined`

The two StatiCrypt steps got merged. Each step must start with its own `- name:` line at 6-space indent, and `env:` / `run:` at 8-space indent. Re-check section 6.2.

### Workflow fails: `ENOENT: no such file or directory, stat 'CBSE/ClassX/index.html'`

The path in `deploy.yml` doesn't match the actual folder name. Run:

```bash
ls CBSE/
```

Fix the path in `deploy.yml` to match, commit, push.

### Password says "Bad password!"

The secret changed after the last encryption. Re-encrypt:

```bash
git commit --allow-empty -m "re-encrypt with current password"
git push
```

### Homepage shows an old class or missing chapter

Wait 1–2 minutes (Pages CDN caches). Try in a private/incognito window or append `?v=1` to the URL.

### `deploy.yml.txt` silently ignored

```bash
ls .github/workflows
```

If you see `deploy.yml.txt`:

```bash
mv .github/workflows/deploy.yml.txt .github/workflows/deploy.yml
```

---

## 11. Secrets reference

| Secret name | Used for | Notes |
|---|---|---|
| `CLASS10_PASSWORD` | CBSE Class-10 page | 16+ chars |
| `ICSE9_PASSWORD` | ICSE Class-9 page | 16+ chars |

Add new class passwords in Settings → Secrets and variables → Actions.

---

## 12. What NOT to do

- **Don't** hand-edit any `index.html` — it's generated and will be overwritten.
- **Don't** put spaces in folder names.
- **Don't** commit your own password into `deploy.yml` — use Secrets.
- **Don't** skip `git pull` before editing on a second laptop.
- **Don't** tell students the site is live until the Actions run is green ✅.
- **Don't** rename HTML files frequently — external links to old files will break.

---

## 13. If a future assistant or collaborator takes over

Give them this file plus:

- Repository: https://github.com/aimsmart123/study-hub
- Live: https://aimsmart123.github.io/study-hub/
- Key files: `generate_index.py` (design/layout lives here), `.github/workflows/deploy.yml` (automation + StatiCrypt), and the folder tree.
- Secrets are stored on GitHub, not in the repo.

They can `gh repo clone aimsmart123/study-hub`, `gh auth login`, and continue.

---

*Keep this file current when you change the folder structure, add a new board/class, or add a new password-protected class.*
