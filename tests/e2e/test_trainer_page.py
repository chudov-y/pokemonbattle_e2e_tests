import allure
import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By

from data.test_trainer_data import TEST_TRAINER_ID
from pages.pokemons_page import PokemonsPage


@pytest.mark.ui
@allure.title("Проверка перехода на страницу тренера")
@allure.description("Проверка, что при клике на кнопку тренера открывается страница с ID тренера")
@allure.tag("PokemonsPage", "TrainerPage")
@allure.severity(allure.severity_level.NORMAL)
def test_get_trainer_page(authorized_user):
    pokemons_page = PokemonsPage(authorized_user)
    pokemons_page.open_page()
    pokemons_page.click(pokemons_page.TRAINER_BUTTON)

    pokemons_page.wait_for_trainer_id(TEST_TRAINER_ID)

    assert pokemons_page.find(pokemons_page.TRAINER_ID_PAGE_TRAINER).text == TEST_TRAINER_ID
    assert pokemons_page.driver.current_url == f"{pokemons_page.BASE_URL}/trainer/{TEST_TRAINER_ID}"

@pytest.mark.ui
@allure.title("Проверка перехода на страницу Premium")
@allure.description("Проверка, что при клике на кнопку Premium открывается страница покупки Premium")
@allure.tag("PokemonsPage", "PremiumPage")
@allure.severity(allure.severity_level.NORMAL)
def test_get_premium_page(authorized_user):
    pokemons_page = PokemonsPage(authorized_user)
    pokemons_page.open_page()
    pokemons_page.click(pokemons_page.TRAINER_BUTTON)
    pokemons_page.click(pokemons_page.PREMIUM_BUTTON)

    assert pokemons_page.driver.current_url == f"{pokemons_page.BASE_URL}/premium"
    assert pokemons_page.find(pokemons_page.PREMIUM_TITLE).text == "Pokemon Premium"

@pytest.mark.ui
@allure.title("Проверка активации достижения 'Начало'")
@allure.description("Проверка, что достижение 'Начало' становится активным при выполнении условия")
@allure.tag("PokemonsPage", "Achievements")
@allure.severity(allure.severity_level.MINOR)
def test_beginning_achievement(authorized_user):
    wait = WebDriverWait(authorized_user, 5)
    pokemons_page = PokemonsPage(authorized_user)
    pokemons_page.open_page()
    pokemons_page.click(pokemons_page.TRAINER_BUTTON)

    wait.until(
        lambda d: "active" in d.find_element(By.ID, "beginning").get_attribute("class")
    )

    element = authorized_user.find_element(By.ID, "beginning")
    assert "active" in element.get_attribute("class")
