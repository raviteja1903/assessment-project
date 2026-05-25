import requests
from config import BASE_URL


def run_layer1():

    print("\n== LAYER 1 ==")

    try:

        response = requests.get(
            f"{BASE_URL}/api/v1/health"
        )

        print("STATUS:", response.status_code)
        print("BODY:", response.text)

    except Exception as e:

        print("LAYER 1 ERROR:", str(e))