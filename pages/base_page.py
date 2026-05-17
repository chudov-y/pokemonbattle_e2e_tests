from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    BASE_URL = "https://pokemonbattle.ru"

    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str):
        self.driver.get(url)

    def find(self, by_locator: tuple[str, str]):
        return self.wait.until(
            EC.visibility_of_element_located(by_locator)
        )

    def click(self, by_locator: tuple[str, str]):
        elem = self.find(by_locator)
        elem.click()
        return elem

    def type(self, by_locator: tuple[str, str], text: str):
        elem = self.find(by_locator)
        elem.clear()
        elem.send_keys(text)
        return elem
