# Repo 1: Lakehouse & Spark Lab

Part of my 126-day Principal Data Architect & Lead Data Engineer preparation plan (Dec 15, 2026 – Apr 19, 2027), running on a zero-RAM browser lab stack.
# Lakehouse & PySpark Zero-RAM Browser Lab

A reproducible, browser-only lab environment for practicing PySpark, Spark UI forensics, Databricks Lakehouse workflows, and Data Structures & Algorithms (DSA)—built on **GitHub Codespaces** and **Databricks Free Edition** so zero heavy workloads run on your local machine.

---

## Architecture & Guardrails

* **GitHub Codespaces (2-core container):** Runs Python 3.11, OpenJDK 17, PySpark, Git LFS, and the Databricks CLI. Hosts live Spark UI on forwarded port `4040`.
* **Databricks Free Edition:** Serverless Lakehouse and SQL execution environment for Delta tables, query plans (`EXPLAIN FORMATTED`), and Databricks workflows.
* **Environment Separation Rule:** Keep personal study accounts, synthetic datasets, and personal tokens strictly separated from any employer/corporate systems. Never commit Personal Access Tokens (PATs), `~/.databrickscfg`, or proprietary data into this repository.

---

## Step 1: Create Your Accounts (One-Time)

1. **GitHub Account:** Sign in or create a personal GitHub account (used for repository hosting and GitHub Codespaces).
2. **Databricks Free Edition Account:**
   * Go to [signup.databricks.com](https://signup.databricks.com) and sign up using a personal email address.
   * Select **Personal / Free Edition** (no credit card required) to provision your serverless Databricks workspace.
   * Bookmark your workspace URL (format: `[https://dbc-xxxxxxxx-xxxx.cloud.databricks.com](https://dbc-xxxxxxxx-xxxx.cloud.databricks.com)`).

---

## Step 2: Configure the Devcontainer (`.devcontainer/devcontainer.json`)

To make sure every fresh Codespace automatically installs Java 17, Python 3.11, Git LFS, PySpark, and the Databricks CLI—and forwards Spark UI port `4040`—ensure `.devcontainer/devcontainer.json` contains:

```json
{
  "name": "Repo 1 - PySpark & Databricks Lab",
  "image": "mcr.microsoft.com/devcontainers/python:3.11",
  "features": {
    "ghcr.io/devcontainers/features/java:1": {
      "version": "17"
    },
    "ghcr.io/devcontainers/features/git-lfs:1": {}
  },
  "forwardPorts": [4040],
  "portsAttributes": {
    "4040": {
      "label": "Spark UI",
      "onAutoForward": "notify"
    }
  },
  "postCreateCommand": "git lfs install && python3 -m pip install --upgrade pip && python3 -m pip install pyspark && curl -fsSL https://raw.githubusercontent.com/databricks/setup-cli/main/install.sh | sh"
}
```

### What Each Setting Does
* **`[mcr.microsoft.com/devcontainers/python:3.11](https://mcr.microsoft.com/devcontainers/python:3.11)`**: Base Linux container with Python 3.11 pre-installed.
* **`java:1` (`version: "17"`)**: Installs OpenJDK 17, required by the Apache Spark JVM engine.
* **`git-lfs:1` & `git lfs install`**: Installs and initializes Git Large File Storage so `git push` never fails on missing `git-lfs` pre-push hooks.
* **`forwardPorts: [4040]`**: Automatically exposes Spark's web UI (`4040`) to your browser via a secure Codespaces URL.
* **`postCreateCommand`**: Upgrades `pip`, installs `pyspark`, and installs the official Databricks CLI when the container builds.

---

## Step 3: Launch GitHub Codespaces & Verify Tools

1. Open your repository on GitHub, click **Code -> Codespaces -> Create codespace on `master`** (or your default branch).
2. Wait for the initial container build (`postCreateCommand`) to finish.
3. Open the Codespaces terminal (**Ctrl + `** or **Terminal -> New Terminal**) and verify all installed tools:

```bash
java -version
python3 --version
python3 -c "import pyspark; print(pyspark.__version__)"
git lfs version
databricks -v
```

### Troubleshooting: Missing `git-lfs` on an Older Container
If you opened a container built *before* adding the `git-lfs` feature and `git push` reports `git-lfs was not found on your path`, install and initialize it manually once:

```bash
sudo apt-get update && sudo apt-get install -y git-lfs
git lfs install
```

---

## Step 4: Verify Live PySpark & Spark UI (Port `4040`)

1. Run a minimal inline PySpark job that pauses so you can inspect the Spark UI:

```bash
python3 -c "
from pyspark.sql import SparkSession
spark = SparkSession.builder.appName('CodespacesVerify').getOrCreate()
df = spark.range(0, 100000).repartition(4)
print('Row count:', df.count())
input('Spark UI is live on port 4040. Press Enter to stop Spark...')
spark.stop()
"
```

2. Open the **Ports** tab in the bottom panel of Codespaces, find port **`4040`**, and click the **Open in Browser** (globe) icon.
3. Confirm the Spark UI loads (`/jobs/`, `/stages/`, `/storage/`, `/executors/`).
4. Return to the terminal and press **Enter** so `spark.stop()` closes the session cleanly.

---

## Step 5: Connect the Databricks CLI via Personal Access Token (PAT)

1. **Generate a PAT in Databricks:**
   * Open your Databricks Free Edition workspace in the browser.
   * Click your user icon (top right) -> **Settings** -> **Developer** -> **Access tokens** -> **Manage** -> **Generate new token**.
   * Give it a label (e.g., `codespaces-cli`), set a lifetime, click **Generate**, and copy the token immediately.
2. **Configure the CLI in Codespaces:**

```bash
databricks configure --profile DEFAULT
```

   * **Databricks Host:** Paste your workspace URL (e.g., `[https://dbc-xxxxxxxx-xxxx.cloud.databricks.com](https://dbc-xxxxxxxx-xxxx.cloud.databricks.com)` with no trailing slash).
   * **Personal Access Token:** Paste your copied token (input is hidden while typing).
   * This writes a hidden configuration file at `~/.databrickscfg` in your container's home directory—outside the Git repository so credentials are never committed.
3. **Verify Authentication:**

```bash
databricks current-user me --profile DEFAULT
```

   * Confirm your Databricks user profile JSON prints without authentication errors.

*(Optional Zero-Rebuild Auth: To avoid re-running `databricks configure` if you ever delete and recreate your Codespace, add `DATABRICKS_HOST` and `DATABRICKS_TOKEN` under **GitHub -> Settings -> Codespaces -> Secrets** for this repository.)*

---

## Step 6: Git Branching & Daily Persistence Workflow

### Recommended Branch Layout
* **`master` (Default Branch):** Clean, verified baseline configurations and completed milestones.
* **`develop`:** Active daily work (labs, PySpark scripts, DSA solutions).
* **`release_itd`:** Staging/stabilization branch before merging into `master`.

To create and push these branches from a clean `master`:

```bash
git checkout -b develop
git push -u origin develop

git checkout -b release_itd
git push -u origin release_itd

git checkout master
```

*(To set `master` as default on GitHub: open **Repository Settings -> General -> Default branch**, switch to `master`, and confirm.)*

### How Persistence Works in Codespaces
* **Pausing vs. Deleting:** Closing your browser pauses your Codespace after ~30 minutes of inactivity. Reopening that same Codespace preserves installed packages, files, and `~/.databrickscfg`.
* **Saving Your Work:** Always keep project folders (`dsa/`, `sql/`, `spark/`, `docs/`) inside `/workspaces/<repo-name>` and push changes to GitHub at the end of every session:

```bash
git status
git add <changed-files>
git commit -m "Describe your change"
git push
```

---

## Repository Structure

```text
.
├── .devcontainer/
│   └── devcontainer.json      # Reproducible Java 17 + Python + PySpark + Git LFS + Databricks CLI container
├── dsa/                       # Data Structures & Algorithms practice solutions
├── docs/                      # Study notes, architecture runbooks, and query plan analyses
└── README.md                  # Full environment setup and operational guide
```

## Day 1 Checklist

- [x] Databricks Free Edition workspace created
- [x] GitHub Codespace spun up and `.devcontainer/devcontainer.json` pushed
- [x] PySpark + Spark UI (port `4040`) verified
- [x] Databricks CLI PAT authentication configured
- [ ] Work Dev read-only baseline checks completed (notes kept out of this repo)
- [ ] DSA — Arrays/Hashing #1 solved and committed

## Next Up: Day 2

- SQL logical execution order, predicate pushdown, and `EXPLAIN FORMATTED` plans in Databricks Free Edition
- DSA — Arrays/Hashing #2