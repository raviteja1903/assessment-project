import json


with open(
    "output/decrypted_records.json",
    "r",
    encoding="utf-8"
) as file:

    records = json.load(file)


print("\n===== RECORD SUMMARY =====\n")


for index, record in enumerate(records):

    data = json.loads(record)

    endpoint = data["endpoint"].split("/")[-1]

    method = data["method"]

    status = data["status_code"]

    segment = data["user_segment"]

    print(
        f"{index+1}. "
        f"{endpoint} | "
        f"{method} | "
        f"{status} | "
        f"{segment}"
    )