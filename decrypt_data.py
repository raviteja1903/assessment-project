from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5

import base64
import json
import os


os.makedirs(
    "output",
    exist_ok=True
)


with open(
    "responses/dataset.json",
    "r",
    encoding="utf-8"
) as file:

    dataset = json.load(file)


with open(
    "private.pem",
    "rb"
) as file:

    key = RSA.import_key(
        file.read()
    )


cipher = PKCS1_v1_5.new(key)


decrypted_records = []


for encrypted in dataset["data"]:

    ciphertext = base64.b64decode(
        encrypted
    )

    plaintext = cipher.decrypt(
        ciphertext,
        None
    )

    try:

        decoded = plaintext.decode()

        decrypted_records.append(decoded)

        print(decoded)

    except:

        pass


with open(
    "output/decrypted_records.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        decrypted_records,
        file,
        indent=4
    )


print("\n===== DONE =====")

print(
    f"TOTAL DECRYPTED: {len(decrypted_records)}"
)