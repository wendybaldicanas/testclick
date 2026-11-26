import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Open the browser once before the tests start, and close it when they are done
@pytest.fixture(scope="module")
def setup_browser():
    global browser, wait
    # Start Chrome and make the window full screen
    browser = webdriver.Chrome()
    browser.maximize_window()
    wait = WebDriverWait(browser, 10)

    # Go to the website and check the page title
    browser.get("https://practicetestautomation.com")
    assert "Practice Test Automation" in browser.title
    time.sleep(2)

    # Click on the "PRACTICE" link
    practice_link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "PRACTICE")))
    practice_link.click()
    time.sleep(2)

    # Click on the "Test Login Page" link
    login_page_link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Test Login Page")))
    login_page_link.click()
    time.sleep(2)

    # Run the tests now
    yield

    # Close the browser after all tests finish
    browser.quit()
    print("\nAll tests finished")


# Helper tool to clear a box and type new words into it
def type_words(box, words):
    box.clear()
    box.send_keys(words)


# Test 1: Check if login works with the right username and password
def test_good_login(setup_browser):
    # Type the right username
    username_box = wait.until(EC.visibility_of_element_located((By.ID, "username")))
    type_words(username_box, "student")
    time.sleep(1)

    # Type the right password
    password_box = browser.find_element(By.ID, "password")
    type_words(password_box, "Password123")
    time.sleep(1)

    # Click the Submit button
    browser.find_element(By.ID, "submit").click()
    time.sleep(2)

    # Check that the web address and welcome message are right
    wait.until(EC.url_contains("://practicetestautomation.com"))
    assert "://practicetestautomation.com" in browser.current_url

    page_words = browser.find_element(By.TAG_NAME, "body").text
    assert "Congratulations" in page_words or "successfully logged in" in page_words

    # Check that the Log out button shows up and click it to reset the page
    logout_button = wait.until(EC.visibility_of_element_located((By.LINK_TEXT, "Log out")))
    assert logout_button.is_displayed()
    time.sleep(2)

    logout_button.click()
    time.sleep(2)


# Test 2: Check if an error shows up when the username is wrong
def test_wrong_username(setup_browser):
    # Type a wrong username and the right password
    username_box = wait.until(EC.visibility_of_element_located((By.ID, "username")))
    type_words(username_box, "incorrectUser")
    time.sleep(1)

    password_box = browser.find_element(By.ID, "password")
    type_words(password_box, "Password123")
    time.sleep(1)

    # Click Submit
    browser.find_element(By.ID, "submit").click()
    time.sleep(2)

    # Check that the wrong username error message shows up
    error_box = wait.until(EC.visibility_of_element_located((By.ID, "error")))
    assert error_box.is_displayed()
    assert error_box.text == "Your username is invalid!"
    time.sleep(2)


# Test 3: Check if an error shows up when the password is wrong
def test_wrong_password(setup_browser):
    # Type the right username and a wrong password
    username_box = wait.until(EC.visibility_of_element_located((By.ID, "username")))
    type_words(username_box, "student")
    time.sleep(1)

    password_box = browser.find_element(By.ID, "password")
    type_words(password_box, "incorrectPassword")
    time.sleep(1)

    # Click Submit
    browser.find_element(By.ID, "submit").click()
    time.sleep(2)

    # Check that the wrong password error message shows up
    error_box = wait.until(EC.visibility_of_element_located((By.ID, "error")))
    assert error_box.is_displayed()
    assert error_box.text == "Your password is invalid!"
    time.sleep(2)
