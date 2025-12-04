from __future__ import annotations

from typing import Optional

from selenium import webdriver
from selenium.webdriver import ChromeOptions, EdgeOptions, FirefoxOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.remote.webdriver import WebDriver
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager

from framework.core.config_loader import CONFIG
from framework.core.logger import get_logger

LOGGER = get_logger(__name__)


def _build_chrome(headless: bool) -> WebDriver:
  options = ChromeOptions()
  if headless:
    options.add_argument("--headless=new")
  options.add_argument("--start-maximized")
  options.add_argument("--disable-gpu")
  service = ChromeService(ChromeDriverManager().install())
  driver = webdriver.Chrome(service=service, options=options)
  return driver


def _build_firefox(headless: bool) -> WebDriver:
  options = FirefoxOptions()
  options.headless = headless
  service = FirefoxService(GeckoDriverManager().install())
  driver = webdriver.Firefox(service=service, options=options)
  return driver


def _build_edge(headless: bool) -> WebDriver:
  options = EdgeOptions()
  if headless:
    options.add_argument("--headless")
  service = EdgeService(EdgeChromiumDriverManager().install())
  driver = webdriver.Edge(service=service, options=options)
  return driver


def get_driver(browser: Optional[str] = None, headless: Optional[bool] = None, grid_url: Optional[str] = None) -> WebDriver:
  browser_name = (browser or CONFIG.get("browser", "chrome")).lower()
  headless = headless if headless is not None else CONFIG.get("headless", False)
  grid = CONFIG.get("grid", {})
  use_grid = grid_url or grid.get("enabled")

  if use_grid:
    remote_url = grid_url or grid.get("url")
    if not remote_url:
      raise ValueError("Grid enabled but no URL specified")
    options = {
      "chrome": ChromeOptions,
      "firefox": FirefoxOptions,
      "edge": EdgeOptions,
    }.get(browser_name)
    if not options:
      raise ValueError(f"Unsupported browser for grid: {browser_name}")
    capabilities = options().to_capabilities()
    driver = webdriver.Remote(command_executor=remote_url, options=options())
  elif browser_name == "chrome":
    driver = _build_chrome(headless)
  elif browser_name == "firefox":
    driver = _build_firefox(headless)
  elif browser_name == "edge":
    driver = _build_edge(headless)
  else:
    raise ValueError(f"Unsupported browser: {browser_name}")

  driver.implicitly_wait(CONFIG.get("implicit_wait", 2))
  driver.set_page_load_timeout(CONFIG.get("page_load_timeout", 30))
  LOGGER.info("Driver initialized for browser=%s headless=%s grid=%s", browser_name, headless, use_grid)
  return driver
