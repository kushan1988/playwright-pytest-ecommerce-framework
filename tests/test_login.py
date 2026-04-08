from pages.login_page import LoginPage
from utils.data_loader import load_test_data

data = load_test_data()

def test_login(page,logger):
    login = LoginPage(page)
    # Login
    logger.info("Starting login test")
    login.load()
    login.login(data["username"], data["password"])
    logger.info("Verifying successful login")
    assert "inventory" in page.url

def test_invalid_login(page):
    login = LoginPage(page)
    login.load()
    login.login("invalid_user", "wrong_pass")

    assert "Epic sadface" in login.get_error_message()
