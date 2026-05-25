import json
import os

def save_json(data, filename):

    os.makedirs("responses", exist_ok=True)

    with open(
        f"responses/{filename}",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=4
        )

    print(f"Saved: responses/{filename}")


def save_binary(data, filename):

    os.makedirs("data", exist_ok=True)

    with open(
        f"data/{filename}",
        "wb"
    ) as file:

        file.write(data)

    print(f"Saved binary: data/{filename}")