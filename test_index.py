import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture(scope="module")
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.get("https://practicetestautomation.com")
    yield browser
    browser.quit()


def login(driver, username, password):
    wait = WebDriverWait(driver, 10)
    user_input = wait.until(EC.visibility_of_element_located((By.ID, "username")))
    user_input.clear()
    user_input.send_keys(username)

    pass_input = driver.find_element(By.ID, "password")
    pass_input.clear()
    pass_input.send_keys(password)

    driver.find_element(By.ID, "submit").click()
    return wait


def test_positive_login(driver):
    wait = login(driver, "student", "Password123")

    assert "logged-in-successfully" in driver.current_url
    assert "Congratulations" in driver.find_element(By.TAG_NAME, "body").text

    logout_btn = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Log out")))
    logout_btn.click()


@pytest.mark.parametrize("username, password, expected_error", [
    ("incorrectUser", "Password123", "Your username is invalid!"),
    ("student", "incorrectPassword", "Your password is invalid!"),
])
def test_negative_login(driver, username, password, expected_error):
    wait = login(driver, username, password)

    error = wait.until(EC.visibility_of_element_located((By.ID, "error")))
    assert error.text == expected_error
