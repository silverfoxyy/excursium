import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.add_argument("--disable-blink-features=AutomationControlled")
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)
driver.maximize_window()

try:
    print("Шаг 1: Открываем страницу заказа...")
    driver.get("https://excursium.com/ekskursiya-dlya-shkolnikov/shedevry-tretyakovskoy-galerei")
    time.sleep(4)

    print("Шаг 2: Нажимаем кнопку заказа (shine)...")
    order_btn = driver.find_element(By.CSS_SELECTOR, "button.shine")
    driver.execute_script("arguments[0].click();", order_btn)
    time.sleep(3)

    print("Шаг 3: Выбираем диапазон '25–34'...")
    group_labels = driver.find_elements(By.CSS_SELECTOR, "[aria-label='Количество учеников'] label")
    driver.execute_script("arguments[0].click();", group_labels[1])
    time.sleep(2)

    print("Шаг 4: Вводим имя заказчика...")
    name_input = driver.find_element(By.ID, "bookingUserName")
    name_input.send_keys("Иван")

    print("Шаг 5: Вводим номер телефона...")
    phone_input = driver.find_element(By.ID, "orderPhone")
    phone_input.send_keys("9991112233")
    time.sleep(1)

    print("Шаг 6: Ставим галочку согласия...")
    agree_check = driver.find_element(By.ID, "agreeCheck")
    driver.execute_script("arguments[0].click();", agree_check)
    time.sleep(2)

    print("Шаг 7: Нажимаем на финальную кнопку 'Отправить заявку'...")

    submit_btn = driver.find_element(By.CSS_SELECTOR, "button[aria-label='Отправить заявку']")

    driver.execute_script("arguments[0].click();", submit_btn)

    print("Шаг 8: Ждем подтверждение отправки...")

    time.sleep(5)

    try:
        success_msg = driver.find_element(By.XPATH, "//*[contains(text(), 'Спасибо! Заявка принята')]")

        if success_msg.is_displayed():
            try:
                order_number_el = driver.find_element(By.CSS_SELECTOR, "span.text-decoration-underline")
                order_num = order_number_el.text  # Получим "#12670"
                print(f"🎉 УСПЕХ! Модальное окно появилось. Номер вашей заявки: {order_num}")
            except:
                print("🎉 УСПЕХ! Модальное окно появилось. Заявка принята.")

            close_btn = driver.find_element(By.CSS_SELECTOR, "button[data-bs-dismiss='modal']")
            driver.execute_script("arguments[0].click();", close_btn)
            print("Тест завершен корректно, окно закрыто.")

    except Exception as e:
        print("ОШИБКА: Окно подтверждения не появилось. Возможно, заявка не ушла.")
        driver.save_screenshot("error_booking.png")

finally:
    print("Завершение теста...")
    driver.quit()
