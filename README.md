# Excuse Me!

Edit the list in `excuse.py`, then rebuild to export it as `dist/assets/excuses.json`.
The browser loads the list once per page and picks an excuse on each click.

## Test and preview

Use Python 3.13 for the same environment as CI. Install the development tools once.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m playwright install --only-shell chromium
```

Activate the virtual environment in each new terminal with `source .venv/bin/activate`.
Run these checks from the repository root. Node.js provides the JavaScript syntax check.

```sh
ruff check .
ruff format --check .
node --check assets/app.js
python -m pytest -v tests/test_excuse.py tests/test_build.py --cov=excuse --cov=build --cov-report=term-missing
python build.py
SITE_DIR=dist python -m pytest -v tests/test_e2e.py
```

For a single command, `python -m pytest` runs all tests with a temporary site.
To preview the site, only Python is required.

```sh
python3 build.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open http://127.0.0.1:8000/ and press Space or click Generate excuse.
Rebuild after editing source files and refresh the page. Stop the server with Ctrl+C.

## GitHub Pages

In the GitHub repository, go to Settings → Pages → Build and deployment
and choose GitHub Actions as the source. Push to main or run the workflow
manually on main to publish. Pull requests targeting main run tests and
build the site without deploying. Only the generated dist folder is uploaded.

After deployment, a smoke test requests the published HTML, JavaScript, clock
and JSON. A failure marks the workflow as failed after publication. It does
not roll back the site.

## Practice secrets and variables

In Settings → Secrets and variables → Actions, create the repository variable
`PRACTICE_ENV` with value `training` and the repository secret `PRACTICE_TOKEN`
with a dummy value that grants no access. Never use a real credential for this exercise.

After the workflow is on main, open Actions → Practice secrets and variables →
Run workflow. Inspect both steps. The first maps the two GitHub values to
environment variables, prints the environment name and checks that the secret
is present. The second confirms those variables were scoped to the first step.
A different step could explicitly request the secret again.

This workflow does not check out code, build the site or deploy to Pages.
