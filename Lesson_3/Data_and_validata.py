import time

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://ru.wikipedia.org/")

url = driver.current_url
print("URL страницы:", url)

current_title = driver.title
print("Заголовок:", current_title)

#assert url == "https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B3%D0%BB%D0%B0%D0%B2%D0%BD%D0%B0%D1%8F_%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B8%D1%86%D0%B0", "Ошибка в url"
#assert current_title == "Википедия — свободная энциклопедия", "Ошибка тайтла"

#print(driver.page_source) //вывести весь html код страницы