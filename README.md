# Playwright + Pytest — OrangeHRM

Lightweight Playwright (Python) test framework for the OrangeHRM demo site. Uses pytest, Playwright sync API, and a Page Object Model (POM).

Prerequisites
- Python 3.8+, pip, git

Quick setup (Windows)
1. python -m venv .venv
2. .\.venv\Scripts\Activate.ps1
3. pip install -r requirements.txt
4. python -m playwright install

Run tests
- Full suite: pytest -q
- Single test: pytest tests/test_orangehrm_website.py::TestOrangeHRMWebsite::test_login_to_hrm_website -q
- HTML report: pytest --html=reports/report.html

Structure
- tests/ — test classes (conftest.py provides fixtures)
- page_objects/ — POM classes (loging_page, admin_page, common)
- utilities/ — helpers and pytest.ini
- resource_data/ — test_input_data.json
- logs/, reports/ — output

Notes
- Base URL is set in tests/conftest.py (change to use env vars if needed).
- Replace time.sleep with Playwright expects for reliability.

CI (brief)
- Use GitHub Actions: setup Python, install deps, run `python -m playwright install`, run pytest, upload reports.

Contributing
- PRs welcome. Follow existing POM patterns and add tests under tests/.

Author: Swital Macwan

This repository contains a Python-based Playwright automation framework for OrangeHRM. It uses pytest with Playwright's sync API, a Page Object Model (page_objects/), centralized test data (resource_data/), and logging configured via utilities/pytest.ini.

This README has been tailored after reviewing the codebase (tests, page_objects, utilities, resource_data).

Contents
- Overview
- Quick setup
- How tests are organized
- Running tests and examples
- Fixtures, page objects & test data
- Logging, reporting, and debugging
- CI example (GitHub Actions)
- How to contribute

Overview
- Tests are written in Python using Playwright's sync API (playwright.sync_api).
- pytest is used as the test runner; tests live in tests/ and use class-scoped fixtures defined in tests/conftest.py.
- Page objects are under page_objects/ grouped by feature (e.g., loging_page, admin_page).
- Test input and sample data live in resource_data/ and utilities/sample_data.json.

Quick setup
1. Create and activate a virtual environment (recommended):

   python -m venv .venv
   .\.venv\Scripts\Activate.ps1   # PowerShell
   .\.venv\Scripts\activate.bat   # cmd.exe

2. Install required packages. If a requirements.txt is present, use it; otherwise install these minimal packages:

   pip install playwright pytest pytest-html

3. Install Playwright browsers:

   python -m playwright install

4. (Optional) Install additional dev tools:

   pip install black isort

Repository layout (observed)
- tests/
  - test_orangehrm_website.py      — test classes that use page objects and fixtures
  - conftest.py                    — browser context and page fixtures
- page_objects/
  - common/base_page.py            — base page with logger
  - loging_page/login_page.py      — Login page object (get_by_placeholder/get_by_role used)
  - admin_page/add_user.py         — Admin page object
  - admin_page/job_title.py        — Job title page object
- utilities/
  - util_tools.py                  — helper to read JSON
  - pytest.ini                     — pytest logging and markers config
- resource_data/
  - test_input_data.json           — structured test data for tests
- README.md

Running tests
- Run full test suite:

  pytest -q

- Run a single test class or test method:

  pytest tests/test_orangehrm_website.py::TestOrangeHRMWebsite::test_login_to_hrm_website -q

- Run tests with markers (markers are defined in utilities/pytest.ini):

  pytest -m sanity

- Generate an HTML report (requires pytest-html):

  pytest --html=reports/report.html --self-contained-html

- Capture Playwright trace/screenshots manually inside tests or add hooks to collect on failure. Example (manual):
  - In conftest, enable context tracing: context.tracing.start(screenshots=True, snapshots=True)
  - On failure, save or stop tracing: context.tracing.stop(path="trace.zip")

Fixtures & browser setup
- tests/conftest.py creates a class-scoped browser context via sync_playwright and opens a page pointing to the OrangeHRM demo login.
- The page_fixture is supplied to test classes via pytest.mark.usefixtures("page_fixture").
- To change base URL, update the URL in conftest.py or modify fixtures to read from environment variables (recommended).

Page Objects & test data
- Page objects use Playwright's get_by_* and locator APIs and inherit from BasePage which provides a logger.
- Keep selectors resilient: prefer get_by_role/get_by_placeholder/get_by_text and avoid brittle absolute XPaths when possible.
- Centralize test data in resource_data/test_input_data.json and load it via utilities/Util.read_json.

Logging & reports
- pytest.ini configures log_cli and a file log at logs/test_execution.logs. Ensure the logs/ directory exists or create it in CI steps.
- For richer HTML output, use pytest-html. For artifacts (screenshots/traces), collect them under reports/ and upload/retain in CI.

Debugging tips
- Run tests in headed mode during development by launching the browser in conftest.py with headless=False, or set the fixture to do so.
- Add small waits only when strictly necessary; prefer Playwright's expect() and locator.wait_for() calls instead of time.sleep.
- To step through Playwright actions, set slow_mo when launching the browser during local debugging.

GitHub Actions CI (example)
Add .github/workflows/ci.yml with steps:
- name: Setup Python
  uses: actions/setup-python@v4
  with: python-version: '3.11'
- name: Install dependencies
  run: |
    python -m pip install --upgrade pip
    pip install -r requirements.txt || pip install playwright pytest pytest-html
- name: Install Playwright browsers
  run: python -m playwright install --with-deps
- name: Run tests
  run: |
    mkdir -p reports logs
    pytest --maxfail=1 --disable-warnings -q --html=reports/report.html || true
- name: Upload reports
  uses: actions/upload-artifact@v4
  with:
    name: playwright-reports
    path: reports/

Best practices & guidelines
- Keep page objects focused: one class per page/screen, methods that perform actions and return either page objects or elements for assertions.
- Tests should assert using Playwright's expect() helpers.
- Avoid hard-coded sleeps; use waits and robust selectors.
- Add new test data to resource_data and reference via utilities.Util.read_json for consistency.

Contributing
- Open issues for bugs or improvement ideas.
- Create PRs against this branch and follow existing test style and logging conventions.

License
- Add an appropriate license file (e.g., MIT) and update this section.

Contact
- For help or questions, open an issue or contact the repository owner/maintainer.

---

If this README looks good, confirm and a small CI workflow and a sample requirements.txt / .gitignore can be added next. You can also request badges, quick-start scripts, or a CONTRIBUTING.md.