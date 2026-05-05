import os
import requests
from http import HTTPStatus


class APIClient:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "trainer_token": os.getenv("TOKEN")
        })

    def get(self, url):
        response = self.session.get(url)
        assert response.status_code == HTTPStatus.OK
        return response.json()

    def post(self, url, json=None):
        response = self.session.post(url, json=json)
        assert response.status_code == HTTPStatus.OK
        return response.json()

class PremiumAPI:
    def __init__(self):
        self.client = APIClient()

    def get_me(self):
        return self.client.get("https://api.pokemonbattle.ru/v2/me")

    def is_premium(self):
        return self.get_me()["data"][0]["is_premium"]

    def buy_premium(self, card_data, days=12):
        return self.client.post(
            "https://lavka.pokemonbattle.ru/payments",
            json={
                "order_type": "premium",
                "details": {
                    "days": days,
                    **card_data
                }
            }
        )

    def cancel_premium(self):
        return self.client.post(
            "https://lavka.pokemonbattle.ru/cancel_premium"
        )