import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    # Open home page and navigate to Test Login Page
    driver.get("https://practicetestautomation.com")
    time.sleep(2)
    
    wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "PRACTICE"))).click()
    time.sleep(2)
    
    wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Test Login Page"))).click()
    time.sleep(2)

    yield driver
    driver.quit()


def attempt_login(driver, username, password):
    wait = WebDriverWait(driver, 10)

    # Enter username
    user_input = wait.until(EC.visibility_of_element_located((By.ID, "username")))
    user_input.clear()
    user_input.send_keys(username)
    time.sleep(1)

    # Enter password
    pass_input = driver.find_element(By.ID, "password")
    pass_input.clear()
    pass_input.send_keys(password)
    time.sleep(1)

    # Click Submit
    driver.find_element(By.ID, "submit").click()
    time.sleep(2)


def test_good_login(driver):
    attempt_login(driver, "student", "Password123")
    wait = WebDriverWait(driver, 10)

    # Wait for URL change and verify
    wait.until(EC.url_contains("logged-in-successfully"))
    assert "logged-in-successfully" in driver.current_url

    # Verify exact heading text
    heading = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "post-title")))
    assert heading.text.strip() == "Logged In Successfully"
    time.sleep(2)

    # Click Log out
    logout_btn = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Log out")))
    logout_btn.click()
    time.sleep(2)


@pytest.mark.parametrize("username, password, expected_error", [
    ("incorrectUser", "Password123", "Your username is invalid!"),
    ("student", "incorrectPassword", "Your password is invalid!")
])
def test_invalid_login(driver, username, password, expected_error):
    attempt_login(driver, username, password)
    wait = WebDriverWait(driver, 10)

    # Verify exact error message
    error_box = wait.until(EC.visibility_of_element_located((By.ID, "error")))
    assert error_box.text.strip() == expected_error
    time.sleep(2)
