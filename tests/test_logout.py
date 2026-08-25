from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import AuthorizationPage, MainPage, PersonalAccountPage
from data import Data


class TestLogout:

    #Проверка выхода из аккаунта
    def test_logout(self, driver_main_page):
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
        
        driver.find_element(*PersonalAccountPage.BUTTON_LOG_OUT).click()
        
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(AuthorizationPage.AUTHORIZATION_BUTTON)
        )
        assert driver.find_element(
            *AuthorizationPage.AUTHORIZATION_BUTTON
        ).is_displayed()