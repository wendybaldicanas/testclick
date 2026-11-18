from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://swisnl.github.io/jQuery-contextMenu/demo.html")
driver.maximize_window()
time.sleep(2)

options = ["Edit", "Cut", "Copy", "Paste", "Delete", "Quit"]
action = ActionChains(driver)

right_click = driver.find_element(By.XPATH, "//span[contains(text(),'right click me')]")
action.context_click(right_click).perform()
time.sleep(0.5)

for option in options:
    item = driver.find_element(By.XPATH, f"//li[contains(@class, 'context-menu-item')][.//span[text()='{option}']]")
    action.move_to_element(item).perform()
    time.sleep(0.5)
    item.click()
    time.sleep(0.5)
    driver.switch_to.alert.accept()
    time.sleep(0.5)
    
    if option != options[-1]:
        action.context_click(right_click).perform()
        time.sleep(0.5)

driver.quit()