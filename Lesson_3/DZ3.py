import time

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

def gde():
    url1 = driver.current_url
    title1 = driver.title
    print("URL:", url1, "Заголовок:", title1) 

driver.get("https://ya.ru")
gde()
driver.get("https://vk.com")
gde()
driver.back()

url = driver.current_url
assert url == "https://ya.ru/", "Не вернулись!"
driver.refresh()
gde()
driver.forward()
assert driver.current_url != url, "Мимо!"
