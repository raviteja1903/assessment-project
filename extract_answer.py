import json


with open(
    "output/decrypted_records.json",
    "r",
    encoding="utf-8"
) as file:

    records = json.load(file)


parsed = []


for record in records:

    data = json.loads(record)

    if data["status_code"] in [200, 201, 204]:

        parsed.append(data)


parsed = sorted(
    parsed,
    key=lambda x: x["endpoint"]
)


print("\n===== ENDPOINT SORT ANALYSIS =====\n")


for position in range(6):

    result = ""

    for item in parsed:

        endpoint = item["endpoint"].split("/")[-1]

        if len(endpoint) > position:

            result += endpoint[position].upper()

    print(
        f"POSITION {position}:",
        result
    )