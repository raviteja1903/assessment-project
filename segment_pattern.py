import json


with open(
    "output/decrypted_records.json",
    "r",
    encoding="utf-8"
) as file:

    records = json.load(file)


print("\n===== SEGMENT INITIALS =====\n")


initials = ""


for record in records:

    data = json.loads(record)

    segment = data["user_segment"]

    parts = segment.split("-")

    for part in parts:

        initials += part[0].upper()


print(initials)
