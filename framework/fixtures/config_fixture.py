from __future__ import annotations

from typing import Dict

import pytest

from framework.core import config_loader


@pytest.fixture(scope="session")
def settings(pytestconfig) -> Dict:
  env = pytestconfig.getoption("--env")
  if env:
    return config_loader.load_config(env)
  return config_loader.CONFIG
