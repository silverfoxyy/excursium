import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)
driver.maximize_window()

try:
    print("Переходим в каталог экскурсий...")
    driver.get("https://excursium.com/ekskursii-dlya-shkolnikov/list")
    time.sleep(5)

    print("Ищем чекбокс 'С обедами'...")
    checkbox = driver.find_element(By.ID, "popolarType_5")

    print("Активируем фильтр...")
    driver.execute_script("arguments[0].click();", checkbox)

    time.sleep(5)
    is_checked = checkbox.is_selected()

    if is_checked:
        print("Тест пройден: Фильтр успешно активирован!")
    else:
        if "filterType" in driver.current_url:
            print("Тест пройден: Параметры фильтрации появились в URL!")
        else:
            print("Ошибка: Фильтр не применился.")

finally:
    print("Закрываем браузер...")
    driver.quit()