import sys, io
from PIL import Image, ImageChops
from pathlib import Path

import os
import pytest

from data.test_trainer_data import TEST_TRAINER_ID
from helpers.api_helpers import PremiumAPI
from pages.login_page import LoginPage
from pages.pokemons_page import PokemonsPage
from selenium.webdriver import Chrome
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    chrome_options = Options()

    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")

    driver = Chrome(options=chrome_options)

    yield driver
    driver.quit()

@pytest.fixture
def authorized_user(driver):

    login_page = LoginPage(driver)
    login_page.open_page()
    login_page.login()

    pokemons_page = PokemonsPage(driver)

    trainer_card = pokemons_page.find(
        pokemons_page.TRAINER_CARD_ID
    )

    assert trainer_card.text == TEST_TRAINER_ID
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


def hide_element(driver, locator):
    if hasattr(locator, "get_attribute"):
        elems = [locator]
    elif isinstance(locator, tuple):
        elems = driver.find_elements(*locator)
    else:
        raise Exception("Некорректный элемент/локатор!")
    for el in elems:
        driver.execute_script(
            "arguments[0].style.transition='none';"
            "arguments[0].style.opacity='0';", el
        )


@pytest.fixture
def screenshot_test(assert_snapshot, request, browser_name):
    def run(
            driver,
            name: str,
            element=None,
            threshold: float = 0.05,
            baseline_dir: str = Path(request.node.fspath).parent.resolve() / "__snapshots__" / browser_name / sys.platform,
            diff_dir: str = Path(request.node.fspath).parent.resolve() / "__screenshot_diffs__",
            mask: list = None
    ):

        # Маскируем динамические элементы (опционально)
        if mask:
            for loc in mask:
                try:
                    hide_element(driver, loc)
                except Exception:
                    pass


        # снимок страницы или узла
        if element is None:  # снимок всей страницы, если элемент не указан
            png = driver.get_screenshot_as_png()
        else:
            if isinstance(element, tuple):  # поиск элемента, если указан локатор для него
                element = driver.find_element(*element)
            png = element.screenshot_as_png  # работа с WebElement напрямую, если передаём уже найденный элемент

        try:
            assert_snapshot(png, name=name, threshold=threshold)
            return
        except (AssertionError, ValueError):
            # AssertionError для отличия скриншотов, ValueError для отличия размеров элементов
            if not os.path.isdir(diff_dir):
                os.mkdir(diff_dir)

            baseline_path = os.path.join(baseline_dir, name)

            if name.lower().endswith(".png"):
                name = name[:-4]

            actual_path   = os.path.join(diff_dir, f"{name}_actual.png")
            base_copy     = os.path.join(diff_dir, f"{name}_baseline.png")
            diff_path     = os.path.join(diff_dir, f"{name}_diff.png")

            actual = Image.open(io.BytesIO(png)).convert("RGBA")
            baseline = Image.open(baseline_path).convert("RGBA")

            actual.save(actual_path)
            baseline.save(base_copy)

            if actual.size != baseline.size:
                w = min(actual.width, baseline.width)
                h = min(actual.height, baseline.height)
                actual = actual.crop((0, 0, w, h))
                baseline = baseline.crop((0, 0, w, h))

            # подсветим различие красным цветом
            diff = ImageChops.difference(baseline, actual)
            mask_img = diff.convert("L").point(lambda v: 255 if v > 10 else 0, mode="1")
            red = Image.new("RGB", actual.size, (255, 0, 0))
            highlight = actual.convert("RGB").copy()
            highlight.paste(red, mask=mask_img)

            highlight.save(diff_path)
            pytest.fail(
                f"Snapshot mismatch for '{name}'. "
                f"See {actual_path}, {base_copy}, {diff_path}"
            )
    return run

