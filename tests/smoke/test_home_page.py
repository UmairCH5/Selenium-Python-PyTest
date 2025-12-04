import pytest


@pytest.mark.smoke
@pytest.mark.ui
def test_home_banner(page, settings):
  home_page = page("home")
  home_page.open(settings["base_url"])
  assert "ToolsQA" in home_page.banner_text()
