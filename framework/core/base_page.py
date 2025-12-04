from __future__ import annotations

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from framework.core.config_loader import CONFIG
from framework.core.logger import get_logger

LOGGER = get_logger(__name__)


class BasePage:
  def __init__(self, driver: WebDriver):
    self.driver = driver
    self.wait = WebDriverWait(driver, CONFIG.get("explicit_wait", 10))

  def go_to(self, url: str):
    LOGGER.info("Navigating to %s", url)
    self.driver.get(url)

  def find(self, by: By, value: str):
    return self.wait.until(EC.presence_of_element_located((by, value)))

  def click(self, by: By, value: str):
    LOGGER.debug("Click element by %s=%s", by, value)
    element = self.wait.until(EC.element_to_be_clickable((by, value)))
    element.click()
    return element

  def type(self, by: By, value: str, text: str):
    LOGGER.debug("Type into element by %s=%s", by, value)
    element = self.find(by, value)
    element.clear()
    element.send_keys(text)
    return element

  def text_of(self, by: By, value: str) -> str:
    element = self.find(by, value)
    return element.text
