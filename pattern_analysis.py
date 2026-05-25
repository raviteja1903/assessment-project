import json


with open(
    "output/decrypted_records.json",
    "r",
    encoding="utf-8"
) as file:

    records = json.load(file)


print("\n===== FIRST LETTERS OF ENDPOINTS =====\n")

endpoint_letters = ""

for record in records:

    data = json.loads(record)

    endpoint = data["endpoint"]

    endpoint_letters += endpoint.split("/")[-1][0]

print(endpoint_letters)


print("\n===== USER SEGMENTS =====\n")

for record in records:

    data = json.loads(record)

    print(data["user_segment"])


print("\n===== METHODS =====\n")

methods = ""

for record in records:

    data = json.loads(record)

    methods += data["method"][0]

print(methods)


print("\n===== STATUS CODES =====\n")

codes = ""

for record in records:

    data = json.loads(record)

    codes += str(data["status_code"])[0]

print(codes)