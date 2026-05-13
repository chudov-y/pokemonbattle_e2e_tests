from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class PremiumPage(BasePage):
    URL = f"{BasePage.BASE_URL}/premium"
    DAYS_INPUT = (By.CSS_SELECTOR, 'input.k_input_days')
    BUY_PREMIUM_BUTTON = (By.ID, 'buy-premium')
    CARD_NUMBER_INPUT = (By.CSS_SELECTOR, 'input.card_number')
    CARD_DATE_INPUT = (By.CSS_SELECTOR, 'input.card_date')
    CARD_CVV_INPUT = (By.CSS_SELECTOR, 'input.card_csv')
    CARD_NAME_INPUT = (By.CSS_SELECTOR, 'input.card_name')
    PAY_BUTTON = (By.XPATH, "//div[@class='style_1_base_button_payment_body']/button[@class='style_1_base_button_payment']")
    THREEDS_CODE_INPUT = (By.CSS_SELECTOR, 'input.threeds_number')
    PAYMENT_SUCCESS_TITLE = (By.CSS_SELECTOR, "h3.payment_status_top_title")
    CANCEL_PREMIUM_BUTTON = (By.ID, 'cancel-premium')
    CANCEL_GO_PREMIUM_BUTTON = (By.ID, 'cancel-go-premium')
    CANCEL_PREMIUM_TITLE = (By.XPATH, "//div[contains(text(), 'Вы отменили подписку')]")
    COST_DAYS = (By.CLASS_NAME, "k_skidka_premium")
    PREMIUM_DAYS_DIV = (By.CLASS_NAME, "k_page_main_premium")
    PAY_FORM = (By.CLASS_NAME, "payment_page_content")


    def __init__(self, driver):
        super().__init__(driver)

    def open_page(self):
        self.open(self.URL)

    def select_days(self, days: str = "12"):
        self.type(self.DAYS_INPUT, days)

    def click_buy_premium(self):
        self.click(self.BUY_PREMIUM_BUTTON)

    def fill_card_data(self, card_data: dict):

        card_element = self.find(self.CARD_NUMBER_INPUT)
        self.driver.execute_script("arguments[0].value = arguments[1];", card_element, card_data["card_number"])
        self.type(self.CARD_DATE_INPUT, card_data["card_actual"])
        self.type(self.CARD_CVV_INPUT, card_data["card_cvv"])
        self.type(self.CARD_NAME_INPUT, card_data["card_name"])

    def wait_discount_visible(self): # дожидаемся что скидка полностью видна
        self.wait.until(
            lambda d: d.find_element(*self.COST_DAYS).get_attribute("style").strip() == ""
        )

    def scroll_to_element(self, by_locator: tuple[str, str]):
        """Скролл до элемента"""
        element = self.find(by_locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)