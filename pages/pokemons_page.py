from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class PokemonsPage(BasePage):
    URL = f"{BasePage.BASE_URL}/"
    TITLE = "Битва покемонов"

    TRAINER_CARD_ID = (By.XPATH, "//div[@class='header_card_trainer_id_num']")
    TRAINER_BUTTON = (By.CLASS_NAME, 'header_card_trainer')
    TRAINER_ID_PAGE_TRAINER = (By.XPATH, "//div[contains (@class, 'attr_id_trainer')]/div/div/div[@class='copy_number_id']")
    PREMIUM_BUTTON = (By.XPATH, "//div[@data-qa='premium']")
    PREMIUM_TITLE = (By.XPATH, "//div[contains(@class, 'k_page_main_premium')]/div[2]/h1[@class='profile__title']")
    TRAINER_DIV = (By.CLASS_NAME, "single_page_body_content_inner_top_list_attr")
    POKEBALL_DIV = (By.XPATH, "//span[text()='Покеболы']/parent::div")
    LEVEL_DIV = (By.XPATH, "//span[text()='Уровень']/parent::div")


    def __init__(self, driver):
       super().__init__(driver)

    def open_page(self):
        self.open(self.URL)

    def wait_for_trainer_id(self, expected_id: str):
        self.wait.until(
            EC.text_to_be_present_in_element(
                self.TRAINER_ID_PAGE_TRAINER,
                expected_id
            )
        )

    def hide_class_active_achievements(self):
        achievements = self.driver.find_elements(By.CSS_SELECTOR, ".achievements_icon")
        for achievement in achievements:
            self.driver.execute_script(
                "arguments[0].classList.remove('active');", achievement
        )



