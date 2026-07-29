# Playwright Python Automation Framework - OrangeHRM

## Overview

This repository contains a **Python-based Playwright automation framework** for testing the OrangeHRM web application.

The framework follows the **Page Object Model (POM)** design pattern and leverages **Pytest, Playwright Sync API, centralized test data management, logging, HTML reporting, and GitHub Actions** for automated test execution.

---

## Tech Stack

- Python
- Playwright
- Pytest
- Page Object Model (POM)
- HTML Reporting
- GitHub Actions
- Git

---

## Framework Structure

```text
Playwright_Automation_OrangeHRM
│
├── tests/             # Test cases and Pytest fixtures
├── page_objects/      # Page Object Model classes
├── utilities/         # Utility methods and configurations
├── resource_data/     # Test data files
├── reports/           # HTML test reports
├── logs/              # Execution logs
└── requirements.txt
```

---

## Test Coverage

- Login functionality
- Admin module workflows
- User management scenarios
- UI validations
- Data-driven test execution

---

## Installation

Clone the repository:

```bash
git clone https://github.com/switalmacwan/switalmacwan-Playwright_Automation_OrangeHRM.git
```

Create a virtual environment:

```bash
python -m venv .venv
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Playwright browsers:

```bash
python -m playwright install
```

---

## Execute Tests

Run all tests:

```bash
pytest -q
```

Generate an HTML report:

```bash
pytest --html=reports/report.html --self-contained-html
```

---

## Reporting

The framework generates:

- HTML test reports
- Execution logs
- Failure debugging information

---

## CI/CD Integration

The framework is integrated with **GitHub Actions** to automatically execute tests on every code push.

**Pipeline Flow**

```text
Code Commit
     │
     ▼
Install Dependencies
     │
     ▼
Install Playwright Browsers
     │
     ▼
Execute Pytest Tests
     │
     ▼
Generate HTML Reports
```

---

## Author

**Swital Macwan**

Senior QA Engineer | SDET

**Skills:** Selenium (Java) • Playwright (Python) • RestAssured • SQL • TestNG • GitHub Actions • Jenkins • ISTQB Certified
