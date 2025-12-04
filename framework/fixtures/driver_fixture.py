from __future__ import annotations

from datetime import datetime
from pathlib import Path

import pytest

from framework.core.driver_factory import get_driver
from framework.core.logger import get_logger

LOGGER = get_logger(__name__)


@pytest.fixture
def driver(request, settings):
  browser = request.config.getoption("--browser")
  headless_opt = request.config.getoption("--headless")
  headless = None
  if headless_opt is not None:
    headless = headless_opt.lower() == "true"
  grid_url = request.config.getoption("--grid-url")

  drv = get_driver(browser=browser, headless=headless, grid_url=grid_url)
  base_url = settings.get("base_url")
  if base_url:
    drv.get(base_url)

  yield drv

  if request.node.rep_call.failed and settings.get("screenshots_on") == "failure":
    _take_screenshot(drv, request.node)

  drv.quit()


def _take_screenshot(driver, node):
  reports_dir = Path("reports") / "screenshots"
  reports_dir.mkdir(parents=True, exist_ok=True)
  filename = f"{node.name}_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.png"
  path = reports_dir / filename
  driver.save_screenshot(str(path))
  LOGGER.error("Saved failure screenshot to %s", path)
