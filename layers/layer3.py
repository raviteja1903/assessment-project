from api.client import make_get_request
from utils.save_data import save_json


COMMON_ENDPOINTS = [

    "/api/v1/public-key",
    "/api/v1/private-key",
    "/api/v1/pubkey",

    "/api/v1/rsa",
    "/api/v1/aes",
    "/api/v1/certificate",

    "/api/v1/crypto/key",
    "/api/v1/decryption-key",

    "/api/v1/key/current",
    "/api/v1/keys/current"
]


def run_layer3():

    print("\n== LAYER 3 ==")

    for endpoint in COMMON_ENDPOINTS:

        response = make_get_request(endpoint)

        if response:

            print(f"Endpoint: {endpoint}")

            filename = endpoint.replace("/", "_")

            if filename == "":
                filename = "root"

            try:

                data = response.json()

                filename += ".json"

                save_json(
                    data,
                    filename
                )

            except:

                print(response.text)

                filename += ".txt"

                with open(
                    f"responses/{filename}",
                    "w",
                    encoding="utf-8"
                ) as file:

                    file.write(response.text)