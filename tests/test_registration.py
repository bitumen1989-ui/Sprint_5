import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from generator import Generators
from locators import RegistrationPage


class TestRegistration:

    #Проверка успешной регистрации
    def test_successful_registration(self, driver_registration_page):
        driver = driver_registration_page
        
        name = Generators.generate_name()
        email = Generators.generate_login()
        password = Generators.generate_valid_password()
        
        driver.find_element(*RegistrationPage.INPUT_NAME).send_keys(name)
        driver.find_element(*RegistrationPage.INPUT_EMAIL).send_keys(email)
        driver.find_element(*RegistrationPage.INPUT_PASSWORD).send_keys(password)
        driver.find_element(*RegistrationPage.REGISTRATION_BUTTON).click()
        
        # Ждем появления кнопки "Войти" (значит регистрация успешна)
        login_button = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(RegistrationPage.AUTHORIZATION_BUTTON)
        )
        
        assert login_button.is_displayed()
        assert login_button.text == 'Войти'
        assert "register" in driver.current_url or "stellarburgers" in driver.current_url

    #Проверка ошибки для некорректного пароля
    def test_registration_incorrect_password(self, driver_registration_page):
        driver = driver_registration_page
        
        name = Generators.generate_name()
        email = Generators.generate_login()
        short_password = Generators.generate_invalid_password()
        
        driver.find_element(*RegistrationPage.INPUT_NAME).send_keys(name)
        driver.find_element(*RegistrationPage.INPUT_EMAIL).send_keys(email)
        driver.find_element(*RegistrationPage.INPUT_PASSWORD).send_keys(short_password)
        driver.find_element(*RegistrationPage.REGISTRATION_BUTTON).click()
        
        error_message = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(RegistrationPage.ERROR_TEXT_PASSWORDS)
        )
        
        assert error_message.text == 'Некорректный пароль'
        assert "register" in driver.current_url

    #Проверка регистрации с пустым именем
    def test_registration_empty_name(self, driver_registration_page):
        driver = driver_registration_page
        
        email = Generators.generate_login()
        password = Generators.generate_valid_password()
        
        # Не заполняем имя!
        driver.find_element(*RegistrationPage.INPUT_EMAIL).send_keys(email)
        driver.find_element(*RegistrationPage.INPUT_PASSWORD).send_keys(password)
        driver.find_element(*RegistrationPage.REGISTRATION_BUTTON).click()
        
        # Проверяем, что остались на странице регистрации
        reg_header = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(RegistrationPage.REGISTRATION_HEADER)
        )
        assert reg_header.is_displayed()
        assert "register" in driver.current_url