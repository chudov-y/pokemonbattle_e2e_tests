from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from conftest import driver
from data.test_trainer_data import TEST_TRAINER_ID
from locators.pokemon_list_locators import PokemonListLocators
from selenium.webdriver.common.by import By


def test_get_trainer_page(authorized_user):
    driver = authorized_user
    wait = WebDriverWait(driver, 3)

    driver.get("https://pokemonbattle.ru/")
    driver.find_element(*PokemonListLocators.trainer_button).click()

    wait.until(
        EC.text_to_be_present_in_element(
            PokemonListLocators.trainer_id_page_trainer,
            TEST_TRAINER_ID
        )
    )

    assert driver.find_element(*PokemonListLocators.trainer_id_page_trainer).text == TEST_TRAINER_ID
    assert driver.current_url == f"https://pokemonbattle.ru/trainer/{TEST_TRAINER_ID}"

def test_get_premium_page(driver, authorized_user):
    driver = authorized_user
    driver.get("https://pokemonbattle.ru/")
    driver.find_element(*PokemonListLocators.trainer_button).click()
    driver.find_element(By.XPATH, "//div[@data-qa='premium']").click()

    assert driver.current_url == "https://pokemonbattle.ru/premium"
    assert driver.find_element(By.XPATH, "//div[contains(@class, 'k_page_main_premium')]/div[2]/h1[@class='profile__title']").text == "Pokemon Premium"

def test_beginning_achievement(authorized_user):
    driver = authorized_user
    wait = WebDriverWait(driver, 5)
    driver.get("https://pokemonbattle.ru/")
    driver.find_element(*PokemonListLocators.trainer_button).click()

    wait.until(
        lambda d: "active" in d.find_element(By.ID, "beginning").get_attribute("class")
    )

    element = driver.find_element(By.ID, "beginning")
    assert "active" in element.get_attribute("class")

