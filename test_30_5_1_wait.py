import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.fixture(autouse=True)
def driver():
    driver = webdriver.Chrome()
    # Переходим на страницу авторизации
    driver.get('https://petfriends.skillfactory.ru/login')
    yield driver
    driver.quit()

def test_show_all_pets(driver):
    # Вводим email
    driver.find_element(By.ID, 'email').send_keys('kuznetsova.mariya7420@gmail.com"')
    # Вводим пароль
    driver.find_element(By.ID, 'pass').send_keys('Test25')
    # Нажимаем на кнопку входа в аккаунт
    driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()
    # Проверяем, что мы оказались на главной странице пользователя: ждем появление элемента
    wait = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, 'h1')))
    assert driver.find_element(By.TAG_NAME, 'h1').text == "PetFriends"

def test_show_all_pets_2(driver):
    # Вводим email
    driver.find_element(By.ID, 'email').send_keys('kuznetsova.mariya7420@gmail.com"')
    # Вводим пароль
    driver.find_element(By.ID, 'pass').send_keys('Test25')
    # Нажимаем на кнопку входа в аккаунт
    driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()
    # Проверяем, что мы оказались на главной странице пользователя: ждем элемент
    driver.implicitly_wait(10)
    assert driver.find_element(By.TAG_NAME, 'h1').text == "PetFriends"
