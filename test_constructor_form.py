from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators
from urls import URL_MAIN_PAGE

class TestBurgerConstructor:

    def test_button_sauces(self, driver):
        driver.get(URL_MAIN_PAGE)
        driver.find_element(*Locators.SAUCES_BUTTON).click()
        active_tab = WebDriverWait(driver, 20).until(EC.visibility_of_element_located(Locators.ACTIVE_TAB))
        assert active_tab.text == 'Соусы'

    def test_button_filling(self, driver):
        driver.get(URL_MAIN_PAGE)
        driver.find_element(*Locators.FILLINGS_BUTTON).click()
        active_tab = WebDriverWait(driver, 20).until(EC.visibility_of_element_located(Locators.ACTIVE_TAB))
        assert active_tab.text == 'Начинки'

    def test_button_buns(self, driver):
        driver.get(URL_MAIN_PAGE)
        driver.find_element(*Locators.BUNS_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.BUN))
        active_tab = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.ACTIVE_TAB))
        assert active_tab.text == 'Булки'
