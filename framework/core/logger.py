from __future__ import annotations

import logging
from logging import Logger
from pathlib import Path
from typing import Optional

_LOG_CACHE: dict[str, Logger] = {}


def get_logger(name: str = "selenium") -> Logger:
  if name in _LOG_CACHE:
    return _LOG_CACHE[name]

  logger = logging.getLogger(name)
  if logger.handlers:
    return logger

  log_level = logging.DEBUG
  logger.setLevel(log_level)

  formatter = logging.Formatter(
    fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
  )

  console = logging.StreamHandler()
  console.setFormatter(formatter)
  logger.addHandler(console)

  log_dir = Path("logs")
  log_dir.mkdir(exist_ok=True)
  file_handler = logging.FileHandler(log_dir / "framework.log")
  file_handler.setFormatter(formatter)
  logger.addHandler(file_handler)

  _LOG_CACHE[name] = logger
  return logger


def attach_pytest_logger(pytest_config) -> Optional[Logger]:
  logger = get_logger()
  pytest_config.pluginmanager.register(logger, name="framework_logger")
  return logger
