import pytest


@pytest.mark.regression
@pytest.mark.ui
def test_login_flow(page, settings):
  login_page = page("login")
  login_page.open(settings["base_url"])

  creds = settings["credentials"]
  login_page.login(creds["username"], creds["password"])

  assert creds["username"] in login_page.logged_in_user()
