from api.client import make_get_request
from utils.save_data import save_json


def run_layer2():

    print("\n== LAYER 2 ==")

    response = make_get_request(
        "/api/v1/dataset"
    )

    if response and response.status_code == 200:

        try:

            data = response.json()

            print("\nDATASET FETCHED SUCCESSFULLY")

            save_json(
                data,
                "_api_v1_dataset.json"
            )

        except Exception as e:

            print("JSON ERROR:", str(e))

    else:

        print("FAILED TO FETCH DATASET")