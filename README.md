# DevOps demo — GitHub Actions (Option A)

Small Flask app + tests + Docker build in CI. Use this for the **SEng5304** presentation demo.

## One-time: put it on GitHub

1. Create a **new empty** repository on [GitHub](https://github.com/new) (no README, no `.gitignore` — this project already has them). Note the repo URL, e.g. `https://github.com/YOUR_ORG/demo-devops.git`.

2. In this folder:

```bash
cd /path/to/demo-devops
git init -b main
git add .
git commit -m "Add CI demo: tests + Docker build on GitHub Actions"
git remote add origin https://github.com/YOUR_ORG/demo-devops.git
git push -u origin main
```

3. Open the repo on GitHub → **Actions** → select the latest **CI** run. You should see **test** (pytest) then **build-image** (Docker).

**During the presentation:** show the green checkmarks, expand the jobs, and mention that the image build only runs after tests pass (`needs: test`).

## Optional checks before pushing

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -v
```

## Local Docker (backup if Actions is slow to load)

```bash
docker compose up --build
```

Then open http://127.0.0.1:5000
