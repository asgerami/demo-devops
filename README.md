# DevOps demo — GitHub Actions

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

