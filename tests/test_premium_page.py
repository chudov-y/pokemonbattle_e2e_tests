import os
from selenium.webdriver.common.by import By


def test_buy_premium(ensure_no_premium, authorized_user):
    driver = authorized_user

    driver.get("https://pokemonbattle.ru/premium")
    driver.find_element(By.CSS_SELECTOR, 'input.k_input_days').send_keys('12')
    driver.find_element(By.ID, 'buy-premium').click()
    card_number_element = driver.find_element(By.CSS_SELECTOR, 'input.card_number')
    driver.execute_script("arguments[0].value = arguments[1];", card_number_element, os.getenv("CARD_NUMBER"))
    driver.find_element(By.CSS_SELECTOR, 'input.card_date').send_keys(os.getenv("CARD_ACTUAL"))
    driver.find_element(By.CSS_SELECTOR, 'input.card_csv').send_keys(os.getenv("CARD_CVV"))
    driver.find_element(By.CSS_SELECTOR, 'input.card_name').send_keys(os.getenv("CARD_NAME"))

    driver.find_element(By.XPATH, "//div[@class='style_1_base_button_payment_body']/button[@class='style_1_base_button_payment']").click()

    driver.find_element(By.CSS_SELECTOR, 'input.threeds_number').send_keys(os.getenv("SECURE_CODE"))
    driver.find_element(By.XPATH, "//div[@class='style_1_base_button_payment_body']/button[@class='style_1_base_button_payment']").click()

    assert driver.find_element(By.CSS_SELECTOR, "h3.payment_status_top_title").text == "Покупка прошла успешно"

def test_cancel_premium(ensure_premium, authorized_user):
    driver = authorized_user
    driver.get("https://pokemonbattle.ru/premium")
    driver.find_element(By.ID, 'cancel-premium').click()
    driver.find_element(By.ID, 'cancel-go-premium').click()
    assert driver.find_element(By.XPATH, "//div[contains(text(), 'Вы отменили подписку')]").is_displayed()