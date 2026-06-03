import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from pages.login_page import LoginPage


def test_login_valid(driver):

    page = LoginPage(driver)

    page.navigate()

    page.enter_username("tomsmith")
    page.enter_password("SuperSecretPassword!")

    page.click_login()

    assert page.is_login_successful()