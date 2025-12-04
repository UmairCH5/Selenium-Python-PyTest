from __future__ import annotations

import pytest

from framework.core.logger import get_logger
from framework.fixtures.config_fixture import settings  # noqa: F401
from framework.fixtures.driver_fixture import driver  # noqa: F401
from framework.fixtures.page_factory import page  # noqa: F401

LOGGER = get_logger(__name__)


def pytest_addoption(parser):
  parser.addoption("--env", action="store", default=None, help="Target environment key from config/test_settings.yaml")
  parser.addoption("--browser", action="store", default=None, help="Browser name (chrome, firefox, edge)")
  parser.addoption(
    "--headless",
    action="store",
    choices=["true", "false"],
    default=None,
    help="Override headless mode explicitly",
  )
  parser.addoption("--grid-url", action="store", default=None, help="Remote Selenium grid URL")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
  outcome = yield
  rep = outcome.get_result()
  setattr(item, "rep_" + rep.when, rep)


@pytest.fixture(scope="session", autouse=True)
def start_banner(settings):
  LOGGER.info("Starting test session with env=%s base_url=%s", settings.get("env", "default"), settings.get("base_url"))
