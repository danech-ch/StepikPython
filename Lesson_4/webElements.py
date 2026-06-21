import time

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service = service)

driver.get("https://aqa-proka4.org/sandbox/web#forms")
driver.find_element(By.ID, "submitBtn").click()
time.sleep(5)
