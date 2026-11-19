import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

driver = webdriver.Chrome()
driver.get("http://jqueryui.com/droppable/")
driver.maximize_window()

driver.switch_to.frame(0)
time.sleep(1)

source = driver.find_element(By.ID,"draggable")
target = driver.find_element(By.ID,"droppable")

action = ActionChains(driver)
action.drag_and_drop(source, target).perform()

time.sleep(2)
driver.quit()