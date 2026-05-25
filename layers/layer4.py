from api.client import make_get_request
from utils.save_data import save_json
from utils.hashing import sha256_hash

import base64
import json


def try_base64(value):

    try:

        decoded_bytes = base64.b64decode(value)

        print("\n== POSSIBLE BASE64 ==")

        print("ENCODED:")
        print(value[:100])

        print("\nDECODED BYTES:")
        print(decoded_bytes[:50])

    except Exception:
        pass


def analyze_records(records):

    print("\n===== DATA ANALYSIS =====")

    print("TOTAL RECORDS:", len(records))

    print("\n===== FIRST 5 RECORDS =====")

    for item in records[:5]:

        print("\nRECORD:")
        print(item[:120])

    print("\n===== CHECKING BASE64 =====")

    for item in records[:10]:

        if isinstance(item, str):

            try_base64(item)

    print("\n===== CHECKING DUPLICATES =====")

    duplicates = set(
        [x for x in records if records.count(x) > 1]
    )

    print("DUPLICATES FOUND:", len(duplicates))

    print("\n===== DATA HASH =====")

    dataset_hash = sha256_hash(
        str(records)
    )

    print("SHA256:", dataset_hash)


def download_all_pages():

    print("\n===== DOWNLOADING ALL PAGES =====")

    all_records = []

    page = 1

    while True:

        print(f"\nFETCHING PAGE: {page}")

        response = make_get_request(
            f"/api/v1/dataset?page={page}"
        )

        if not response:
            break

        if response.status_code != 200:
            break

        try:

            data = response.json()

            records = data.get("data", [])

            all_records.extend(records)

            print(
                f"RECORDS FETCHED: {len(records)}"
            )

            print(
                f"TOTAL SO FAR: {len(all_records)}"
            )

            if not data.get("has_more"):
                break

            page += 1

        except Exception as e:

            print("DOWNLOAD ERROR:", str(e))
            break

    save_json(
        all_records,
        "all_records.json"
    )

    return all_records


def run_layer4():

    print("\n===== LAYER 4 =====")

    all_records = download_all_pages()

    analyze_records(all_records)

    print("\n===== STATS ENDPOINT =====")

    stats_response = make_get_request(
        "/api/v1/stats"
    )

    if stats_response:

        try:

            stats_data = stats_response.json()

            print(
                json.dumps(
                    stats_data,
                    indent=4
                )
            )

            save_json(
                stats_data,
                "stats.json"
            )

        except Exception as e:

            print("STATS ERROR:", str(e))