import json
import re
from collections import Counter


with open(
    "output/decrypted_records.json",
    "r",
    encoding="utf-8"
) as file:

    records = json.load(file)


all_words = []


for record in records:

    matches = re.findall(
        r"[A-Za-z]+",
        record
    )

    for word in matches:

        word = word.lower()

        if len(word) > 3:

            all_words.append(word)


counter = Counter(all_words)


print("\n===== MOST COMMON WORDS =====\n")


for word, count in counter.most_common(100):

    print(word, ":", count)