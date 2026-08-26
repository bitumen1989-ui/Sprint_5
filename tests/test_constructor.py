from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import Construction


class TestConstructorPage:

    #Проверка перехода к разделу 'Булки'
    def test_transition_to_bun_success(self, driver_main_page):
        driver = driver_main_page
        
        driver.find_element(*Construction.SAUCES_SECTION).click()
        driver.find_element(*Construction.BUNS_SECTION).click()
        
        bun_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Construction.BUNS_SECTION_SELECTED)
        )

        parent = bun_element.find_element(By.XPATH, '..')
        assert "current" in parent.get_attribute("class")

    #Проверка перехода к разделу 'Соусы'
    def test_transition_to_sauces_success(self, driver_main_page):
        driver = driver_main_page
        
        driver.find_element(*Construction.SAUCES_SECTION).click()
        
        sauces_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Construction.SAUCES_SECTION_SELECTED)
        )

        parent = sauces_element.find_element(By.XPATH, '..')
        assert "current" in parent.get_attribute("class")

    #Проверка перехода к разделу 'Начинки'
    def test_transition_to_topping_success(self, driver_main_page):
        driver = driver_main_page
        
        driver.find_element(*Construction.TOPPINGS_SECTION).click()
        
        topping_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Construction.TOPPINGS_SECTION_SELECTED)
        )

        parent = topping_element.find_element(By.XPATH, '..')
        assert "current" in parent.get_attribute("class")
