import os
import time
import allure
import pytest

from data.test_trainer_data import TEST_TRAINER_ID
from pages.pokemons_page import PokemonsPage
from pages.premium_page import PremiumPage


@allure.title("Скриншот страницы тренера")
@allure.tag("Screenshot", "TrainerPage")
@allure.severity(allure.severity_level.NORMAL)
def test_screenshot_trainer_page(authorized_user, screenshot_test):
    pokemons_page = PokemonsPage(authorized_user)
    pokemons_page.open_page()
    pokemons_page.click(pokemons_page.TRAINER_BUTTON)
    pokemons_page.wait_for_trainer_id(TEST_TRAINER_ID)
    pokemons_page.hide_class_active_achievements()

    screenshot_test(authorized_user, name="trainer_page_trainer_div.png",
                    element=pokemons_page.TRAINER_DIV,
                    mask=[pokemons_page.POKEBALL_DIV, pokemons_page.LEVEL_DIV])


@allure.title("Скриншот страницы Premium с разным количеством дней")
@allure.tag("Screenshot", "PremiumPage")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize("days", ["12", "40", "185", "500"])
def test_screenshot_days_premium_page(authorized_user, screenshot_test, days):
    premium_page = PremiumPage(authorized_user)
    premium_page.open_page()
    premium_page.scroll_to_element(premium_page.PREMIUM_DAYS_DIV)
    premium_page.select_days(days)
    premium_page.wait_discount_visible()

    screenshot_test(authorized_user, name=f"premium_page_premium_{days}_days_div_.png",
                    element=premium_page.PREMIUM_DAYS_DIV)


@allure.title("Скриншот формы ввода данных карты")
@allure.tag("Screenshot", "PremiumPage", "Payment")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize(
    "card_param, expected_text, test_id",
    [
        (
                {
                    "card_number": "",
                    "card_name": "",
                    "card_actual": "",
                    "card_cvv": "",
                },
                "Неверные данные карты",
                "empty_form"
        ),
        (
                {
                    "card_number": os.getenv("CARD_NUMBER"),
                    "card_name": os.getenv("CARD_NAME"),
                    "card_actual": os.getenv("CARD_ACTUAL"),
                    "card_cvv": os.getenv("CARD_CVV")
                },
                "Покупка прошла успешно",
                "valid_card"
        ),
        (
                {
                    "card_number": "1111111111111111",
                    "card_name": os.getenv("CARD_NAME"),
                    "card_actual": os.getenv("CARD_ACTUAL"),
                    "card_cvv": os.getenv("CARD_CVV")
                },
                "Неверный номер карты",
                "invalid_card_number"
        ),
        (
                {
                    "card_number": os.getenv("CARD_NUMBER"),
                    "card_name": os.getenv("CARD_NAME"),
                    "card_actual": "02/98",
                    "card_cvv": os.getenv("CARD_CVV")
                },
                "Неверный срок действия карты",
                "invalid_expiration_date"
        ),
    ],
    ids=["empty_form", "valid_card", "invalid_card_number", "invalid_expiration_date"]
)
def test_screenshot_card_input_premium_page(authorized_user, screenshot_test, card_param, expected_text, test_id):
    premium_page = PremiumPage(authorized_user)
    premium_page.open_page()
    premium_page.select_days()
    premium_page.click_buy_premium()
    premium_page.fill_card_data(card_param)
    time.sleep(3)
    screenshot_test(authorized_user, name=f"premium_page_card_input_{test_id}_div.png",
                    element=premium_page.PAY_FORM)