# Playwright Python UI Automation
Medium-complexity UI automation framework: Page Object Model, fixtures, trace/screenshot on failure, data-driven tests, and a self-contained demo app so tests run anywhere without external sites.
## Run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
pytest -q
```
## Structure
- `demo/index.html` — local checkout demo app under test
- `pages/` — page objects (locators + actions, no assertions)
- `tests/` — pytest specs (happy path, validation, cart maths)
- `conftest.py` — browser/context fixtures, failure artefacts
