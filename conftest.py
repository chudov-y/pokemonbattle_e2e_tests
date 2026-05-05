import os

import pytest
from selenium.webdriver import Chrome

from data.test_trainer_data import TEST_TRAINER_ID
from helpers.api_helpers import PremiumAPI
from locators.login_page_locators import LoginPageLocators
from locators.pokemon_list_locators import PokemonListLocators


@pytest.fixture
def driver():
    driver = Chrome()
    yield driver
    driver.quit()

@pytest.fixture
def authorized_user(driver):
    driver.implicitly_wait(2)
    driver.get("https://pokemonbattle.ru/")
    driver.find_element(*LoginPageLocators.login_input).send_keys(os.getenv("LOGIN"))
    driver.find_element(*LoginPageLocators.password_input).send_keys(os.getenv("PASSWORD"))
    driver.find_element(*LoginPageLocators.login_button).click()

    assert driver.find_element(*PokemonListLocators.trainer_card_id).text == TEST_TRAINER_ID
    assert driver.current_url == "https://pokemonbattle.ru/"

    yield driver

@pytest.fixture
def premium_api():
    return PremiumAPI()

@pytest.fixture
def ensure_no_premium(premium_api):
    premium_api.get_me()
    if premium_api.is_premium():
        premium_api.cancel_premium()
    yield
    premium_api.cancel_premium()

@pytest.fixture
def card_data():
    return {
        "card_number": os.getenv("CARD_NUMBER"),
        "card_name": os.getenv("CARD_NAME"),
        "card_actual": os.getenv("CARD_ACTUAL"),
        "card_cvv": os.getenv("CARD_CVV"),
        "secure_code": os.getenv("SECURE_CODE")
    }

@pytest.fixture
def ensure_premium(premium_api, card_data):
    if not premium_api.is_premium():
        premium_api.buy_premium(card_data)
    yield



