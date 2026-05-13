from selenium.webdriver.common.by import By

from data.test_trainer_data import TEST_TRAINER_ID


class PokemonListLocators:

    trainer_card_id = (By.XPATH, "//div[@class='header_card_trainer_id_num']")
    trainer_button = (By.CLASS_NAME, 'header_card_trainer')
    trainer_id_page_trainer = (By.XPATH, "//div[contains (@class, 'attr_id_trainer')]/div/div/div[@class='copy_number_id']")