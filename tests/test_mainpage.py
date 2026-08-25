from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import AuthorizationPage, MainPage, PersonalAccountPage
from data import Data


# Базовый URL (для проверок)
BASE_URL = 'https://stellarburgers.education-services.ru'


class TestPersonalAccount:

    #Проверка перехода в личный кабинет
    def test_transition_to_personal_account(self, driver_main_page):
        driver = driver_main_page
        
        driver.find_element(*AuthorizationPage.AUTHORIZATION_BUTTON_MAIN).click()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(AuthorizationPage.AUTHORIZATION_FORM)
        )
        driver.find_element(*AuthorizationPage.INPUT_EMAIL).send_keys(Data.EMAIL)
        driver.find_element(*AuthorizationPage.INPUT_PASSWORD).send_keys(Data.PASSWORD)
        driver.find_element(*AuthorizationPage.AUTHORIZATION_BUTTON).click()
        
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPage.BUTTON_ORDER)
        )
        
        driver.find_element(*MainPage.BUTTON_ACCOUNT).click()
        
        profile_section = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(PersonalAccountPage.PROFILE_SECTION_ACTIVE)
        )
        assert profile_section.is_displayed()
        assert "profile" in driver.current_url

    #Проверка перехода в конструктор по клику на 'Конструктор' из ЛК
    def test_transition_to_constructor_from_account(self, driver_main_page):
        driver = driver_main_page
        
        driver.find_element(*AuthorizationPage.AUTHORIZATION_BUTTON_MAIN).click()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(AuthorizationPage.AUTHORIZATION_FORM)
        )
        driver.find_element(*AuthorizationPage.INPUT_EMAIL).send_keys(Data.EMAIL)
        driver.find_element(*AuthorizationPage.INPUT_PASSWORD).send_keys(Data.PASSWORD)
        driver.find_element(*AuthorizationPage.AUTHORIZATION_BUTTON).click()
        
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPage.BUTTON_ORDER)
        )
        
        driver.find_element(*MainPage.BUTTON_ACCOUNT).click()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(PersonalAccountPage.PROFILE_SECTION_ACTIVE)
        )
        
        driver.find_element(*PersonalAccountPage.BUTTON_CONSTRUCTION_INACTIVE).click()
        
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPage.BUTTON_ORDER)
        )
        assert driver.current_url.rstrip('/') == BASE_URL.rstrip('/')

    #Проверка перехода в конструктор по клику на логотип Stellar Burgers из ЛК
    def test_transition_to_constructor_by_logo_from_account(self, driver_main_page):
        driver = driver_main_page
        
        driver.find_element(*AuthorizationPage.AUTHORIZATION_BUTTON_MAIN).click()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(AuthorizationPage.AUTHORIZATION_FORM)
        )
        driver.find_element(*AuthorizationPage.INPUT_EMAIL).send_keys(Data.EMAIL)
        driver.find_element(*AuthorizationPage.INPUT_PASSWORD).send_keys(Data.PASSWORD)
        driver.find_element(*AuthorizationPage.AUTHORIZATION_BUTTON).click()
        
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPage.BUTTON_ORDER)
        )
        
        driver.find_element(*MainPage.BUTTON_ACCOUNT).click()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(PersonalAccountPage.PROFILE_SECTION_ACTIVE)
        )
        
        driver.find_element(*MainPage.LOGO).click()
        
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPage.BUTTON_ORDER)
        )
        assert driver.current_url.rstrip('/') == BASE_URL.rstrip('/')