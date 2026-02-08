import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.maximize_window()

try:
    print("Открываем страницу логина...")
    driver.get("https://excursium.com/Client/Login")
    time.sleep(2)

    print("Вводим данные...")
    email_input = driver.find_element(By.CSS_SELECTOR, "input[type='email']")
    email_input.send_keys("fariw28911@helesco.com")

    password_input = driver.find_element(By.CSS_SELECTOR, "input[type='password']")
    password_input.send_keys("qqq111")

    login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    login_button.click()

    time.sleep(3)
    print(f"Текущий адрес страницы: {driver.current_url}")

    current_url = driver.current_url
    assert "login" not in current_url, "Ошибка: мы всё еще на странице логина, вход не выполнен!"
    print("Тест пройден успешно: вход выполнен!")

finally:
    print("Закрываем браузер...")
    driver.quit()