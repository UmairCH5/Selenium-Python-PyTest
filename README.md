# Selenium + PyTest Reference Framework

A scalable, page-object-model (POM) oriented Selenium automation framework powered by PyTest. It includes config-driven environments, reusable fixtures, sample tests, and CI/CD integrations so you can clone and start delivering UI coverage immediately.

## Highlights
- **Page Object Model:** Strong separation between page behavior and test logic.
- **Config-first:** YAML + Python configs describe browsers, environments, and page modules.
- **Fixtures everywhere:** Driver, config, and data fixtures keep tests clean and composable.
- **Sample suites:** Smoke and regression samples demonstrate structure and tagging.
- **CI ready:** GitHub Actions, Jenkinsfile, and Azure Pipelines examples included.

## Project Layout
```
Selenium_Python_Pytest/
├── ci/                  # CI/CD integrations
├── config/              # Environment + page configs
├── framework/           # Core framework code
├── resources/           # External data files
├── tests/               # PyTest suites
├── requirements.txt     # Python dependencies
└── pytest.ini           # PyTest configuration
```

## Getting Started
1. `python -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. `pytest -m smoke`

## Extending
- Add new page objects in `framework/pages` and register them in `config/pom_config.py`.
- Use environment overrides via `ENV_NAME` (see `config/test_settings.yaml`).
- Pass `--browser`, `--headless`, or `--grid-url` at runtime.

## CI/CD
- GitHub Actions: `ci/github/workflows/pytest.yml`
- Jenkins: `ci/jenkins/Jenkinsfile`
- Azure Pipelines: `ci/azure/azure-pipelines.yml`

Feel free to customize fixtures, add service layers, or plug into your preferred reporting strategy.
