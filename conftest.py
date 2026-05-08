import os

import pytest
from selenium.webdriver import Chrome

from data.test_trainer_data import TEST_TRAINER_ID
from helpers.api_helpers import PremiumAPI
from locators.login_page_locators import LoginPageLocators
from locators.pokemon_list_locators import PokemonListLocators
from pages.login_page import LoginPage
from pages.pokemons_page import PokemonsPage


@pytest.fixture
def driver():
    driver = Chrome()
    yield driver
    driver.quit()

@pytest.fixture
def authorized_user(driver):

    login_page = LoginPage(driver)
    login_page.open_page()
    login_page.login()

    pokemons_page = PokemonsPage(driver)
    assert pokemons_page.find(pokemons_page.TRAINER_CARD_ID).text == TEST_TRAINER_ID
    assert pokemons_page.driver.current_url == pokemons_page.URL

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



