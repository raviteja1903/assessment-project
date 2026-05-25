import requests

from config import BASE_URL
from api.auth import get_headers


def make_get_request(endpoint):

    url = f"{BASE_URL}{endpoint}"

    try:

        response = requests.get(
            url,
            headers=get_headers()
        )

        print("\n REQUEST ")

        print("URL:")
        print(url)

        print("\nSTATUS:")
        print(response.status_code)

        print("\n== HEADERS ==")

        for key, value in response.headers.items():

            print(f"{key}: {value}")

        print("\n== BODY ==")

        print(response.text)

        print("\n== RATE LIMIT INFO ==")

        print(
            "LIMIT:",
            response.headers.get(
                "ratelimit-limit"
            )
        )

        print(
            "REMAINING:",
            response.headers.get(
                "ratelimit-remaining"
            )
        )

        print(
            "RESET:",
            response.headers.get(
                "ratelimit-reset"
            )
        )

        print("\n=============================\n")

        return response

    except Exception as e:

        print(
            "REQUEST ERROR:",
            str(e)
        )

        return None