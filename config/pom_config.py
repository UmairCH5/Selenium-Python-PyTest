"""Central place to describe Page Object Model metadata.

Tests rarely import page classes directly; they look them up via this
registry so the framework can construct the correct object dynamically.
"""
from __future__ import annotations

from dataclasses import dataclass
from importlib import import_module
from typing import Dict, Type

from framework.core.base_page import BasePage


@dataclass(frozen=True)
class PageEntry:
  name: str
  class_path: str
  url_segment: str | None = None

  def resolve(self) -> Type[BasePage]:
    module_name, class_name = self.class_path.rsplit(".", maxsplit=1)
    module = import_module(module_name)
    return getattr(module, class_name)


POM_REGISTRY: Dict[str, PageEntry] = {
  "home": PageEntry(name="home", class_path="framework.pages.home_page.HomePage"),
  "login": PageEntry(name="login", class_path="framework.pages.login_page.LoginPage", url_segment="/login"),
  "signup": PageEntry(name="signup", class_path="framework.pages.signup_page.SignUpPage"),
  "product": PageEntry(name="product", class_path="framework.pages.product_page.ProductPage"),
  "cart": PageEntry(name="cart", class_path="framework.pages.cart_page.CartPage"),
  "checkout": PageEntry(name="checkout", class_path="framework.pages.checkout_page.CheckoutPage"),
}


def get_page_class(key: str) -> Type[BasePage]:
  try:
    return POM_REGISTRY[key].resolve()
  except KeyError as exc:
    raise KeyError(f"Page '{key}' is not registered in the POM registry") from exc

