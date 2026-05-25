import json
import base64


with open(
    "responses/dataset.json",
    "r",
    encoding="utf-8"
) as file:

    dataset = json.load(file)


encrypted = dataset["data"][0]

print("\nENCRYPTED:")
print(encrypted[:100])


decoded = base64.b64decode(encrypted)

print("\nDECODED BYTES:")
print(decoded[:100])

print("\nBYTE LENGTH:")
print(len(decoded))