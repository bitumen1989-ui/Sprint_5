import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators import AuthorizationPage, RegistrationPage, RecoveryPasswordPage
from data import Data


@pytest.fixture
def driver():
    """Базовая фикстура для драйвера"""
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def driver_main_page(driver):
    """Открывает главную страницу"""
    driver.get(Data.BASE_URL)
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(AuthorizationPage.AUTHORIZATION_BUTTON_MAIN)
    )
    return driver


@pytest.fixture
def driver_registration_page(driver):
    """Открывает страницу регистрации"""
    driver.get(Data.REGISTRATION_URL)
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(RegistrationPage.REGISTRATION_FORM)
    )
    return driver


@pytest.fixture
def driver_forgot_password_page(driver):
    """Открывает страницу восстановления пароля"""
    driver.get(Data.FORGOT_PASSWORD_URL)
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(RecoveryPasswordPage.RECOVERY_FORM)
    )
    return driver
