# Repo 1: Lakehouse & Spark Lab

Part of my 126-day Principal Data Architect & Lead Data Engineer preparation plan (Dec 15, 2026 – Apr 19, 2027), running on a zero-RAM browser lab stack (`codeismylifeever@gmail.com`) strictly separated from work environments.

## Day 1 Setup Summary (Dec 15, 2026)

- **Environment:** GitHub Codespaces (2-core container) + Databricks Free Edition
- **Runtime & Tools:** OpenJDK 17, Python 3.11, PySpark 4.3.0, Git LFS, Databricks CLI
- **Spark UI:** Verified live forwarding on port `4040` (`/jobs/`)
- **Databricks CLI:** Configured profile with Personal Access Token (`~/.databrickscfg` kept outside Git)
- **Branch Strategy:** `master` (default) alongside `develop` and `release_itd`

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