import os
import requests

EXCHANGE_API_KEY = os.getenv("EXCHANGE_API_KEY")


def get_exchange_rates(base="USD"):

    url = f"https://v6.exchangerate-api.com/v6/{EXCHANGE_API_KEY}/latest/{base}"

    response = requests.get(url)
    data = response.json()

    return {
        "base": base,
        "rates": {
            "INR": data["conversion_rates"]["INR"],
            "EUR": data["conversion_rates"]["EUR"],
            "GBP": data["conversion_rates"]["GBP"]
        }
    }