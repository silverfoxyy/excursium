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
    print("Открываем главную страницу...")
    driver.get("https://excursium.com")
    time.sleep(3)

    print("Ищем строку поиска...")
    time.sleep(3)

    search_input = driver.find_element(By.ID, "searchText")

    print("Вводим текст запроса...")
    search_input.send_keys("Кремль")
    time.sleep(2)

    print("Запускаем поиск...")
    search_input.send_keys("\n")
    time.sleep(5)

    results = driver.find_elements(By.CSS_SELECTOR, ".excursion-card, .product-item")

    if len(results) > 0:
        print(f"Тест пройден: Найдено {len(results)} экскурсий по запросу 'Кремль'")
    else:

        page_text = driver.find_element(By.TAG_NAME, "body").text
        assert "Кремль" in page_text, "Ошибка: Ключевое слово не найдено в результатах поиска!"
        print("Тест пройден: Текст запроса присутствует на странице результатов.")

finally:
    print("Закрываем браузер...")
    driver.quit()
