from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Dict

import yaml

from framework.core.logger import get_logger

LOGGER = get_logger(__name__)
CONFIG_FILE = Path(__file__).resolve().parents[2] / "config" / "test_settings.yaml"


def _merge_dict(base: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
  result = base.copy()
  for key, value in override.items():
    if isinstance(value, dict) and isinstance(result.get(key), dict):
      result[key] = _merge_dict(result[key], value)
    else:
      result[key] = value
  return result


def load_config(env: str | None = None) -> Dict[str, Any]:
  env_name = env or os.getenv("ENV_NAME", "default")
  with CONFIG_FILE.open() as fh:
    data = yaml.safe_load(fh) or {}
  default_cfg = data.get("default", {})
  env_cfg = data.get(env_name, {})
  merged = _merge_dict(default_cfg, env_cfg)

  # Resolve ${VAR:-fallback} syntax
  def resolve(value: Any):
    if isinstance(value, str) and value.startswith("${") and value.endswith("}"):
      inner = value[2:-1]
      if ":-" in inner:
        var_name, fallback = inner.split(":-", maxsplit=1)
        return os.getenv(var_name, fallback)
      return os.getenv(inner, value)
    if isinstance(value, dict):
      return {k: resolve(v) for k, v in value.items()}
    if isinstance(value, list):
      return [resolve(v) for v in value]
    return value

  resolved = resolve(merged)
  resolved.setdefault("env", env_name)
  LOGGER.info("Loaded config for env=%s", env_name)
  return resolved


CONFIG = load_config()
