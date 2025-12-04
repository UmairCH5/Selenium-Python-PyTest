from __future__ import annotations

import pytest

from config.pom_config import get_page_class


@pytest.fixture
def page(driver):
  def _create(page_key: str):
    page_cls = get_page_class(page_key)
    return page_cls(driver)
  return _create
