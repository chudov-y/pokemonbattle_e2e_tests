import allure

from pages.premium_page import PremiumPage

@allure.title("Покупка Premium подписки")
@allure.description("Проверка успешной покупки Premium подписки с валидными данными карты")
@allure.tag("PremiumPage", "Payment")
@allure.severity(allure.severity_level.CRITICAL)
def test_buy_premium(ensure_no_premium, authorized_user, card_data):
    premium_page = PremiumPage(authorized_user)
    premium_page.open_page()
    premium_page.select_days()
    premium_page.click_buy_premium()
    premium_page.fill_card_data(card_data)
    premium_page.click(premium_page.PAY_BUTTON)
    premium_page.find(premium_page.THREEDS_CODE_INPUT).send_keys(card_data["secure_code"])
    premium_page.click(premium_page.PAY_BUTTON)

    assert premium_page.find(premium_page.PAYMENT_SUCCESS_TITLE).text == "Покупка прошла успешно"


@allure.title("Отмена Premium подписки")
@allure.description("Проверка успешной отмены активной Premium подписки")
@allure.tag("PremiumPage", "Subscription")
@allure.severity(allure.severity_level.CRITICAL)
def test_cancel_premium(ensure_premium, authorized_user):
    premium_page = PremiumPage(authorized_user)
    premium_page.open_page()
    premium_page.find(premium_page.CANCEL_PREMIUM_BUTTON).click()
    premium_page.find(premium_page.CANCEL_GO_PREMIUM_BUTTON).click()
    assert premium_page.find(premium_page.CANCEL_PREMIUM_TITLE).is_displayed()
