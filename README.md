# DevOps demo — GitHub Actions (Option A)

Small Flask app with **lint → test → Docker image** in CI. For **SEng5304** / Introduction to DevOps presentation.

## What the pipeline does

On every **push**, **pull request**, or manual **Run workflow** (Actions → CI → Run workflow):

```mermaid
flowchart LR
  subgraph gates[Quality gates — parallel]
    L[lint]
    T[test]
  end
  L --> B[build-image]
  T --> B
```

| Job | Purpose |
|-----|--------|
| **lint** | [Ruff](https://docs.astral.sh/ruff/) — style, common bugs, import order, and **format check** (`ruff format --check`). |
| **test** | [pytest](https://pytest.org/) — API behaviour (`/` and `/health`). |
| **build-image** | Builds the **Docker** image **only if both lint and test pass** (`needs: [lint, test]`). Image is **not** pushed to a registry (demo only). |

This matches common practice: **fast feedback** in parallel, **expensive steps** (here: Docker build) after all cheap checks succeed.

## One-time: put it on GitHub

1. Create a **new empty** repository on [GitHub](https://github.com/new) (no README, no `.gitignore` — this project already has them).

2. In this folder:

```bash
cd /path/to/demo-devops
git init -b main
git add .
git commit -m "Add CI demo: Flask app, pytest, Docker, GitHub Actions"
git remote add origin https://github.com/YOUR_ORG/demo-devops.git
git push -u origin main
```

3. Open **Actions** → latest **CI** run. You should see **lint** and **test** side by side, then **build-image**.

### During the presentation

1. Show the **graph**: two jobs feeding into **build-image** — “parallel gates, then artifact.”
2. Open **lint** → Ruff steps; **test** → pytest output; **build-image** → Docker build summary.
3. Mention **feedback loop**: broken style or tests **block** the image build, so you fix issues before packaging.

### Optional: show a **red** pipeline (failed CI)

- **Fail tests:** in `tests/test_app.py`, change e.g. `assert data["service"] == "demo-devops"` to `assert data["service"] == "wrong"`, commit, push — **test** fails → **build-image** is **skipped**.
- **Fail lint:** add a line like `import os` at the top of `app/main.py` without using `os`, or break formatting badly — **lint** fails → **build-image** skipped.
- Revert with another commit so `main` stays green.

## Optional checks before pushing

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
ruff check . && ruff format --check .
pytest -v
```

## Local Docker (backup if Actions is slow to load)

```bash
docker compose up --build
```

Then open http://127.0.0.1:5000

## Local “mini pipeline” script

```bash
./scripts/demo-local.sh
```

Runs Ruff, pytest, `docker build`, then `docker run` (stops on first failure, like CI).
