# scanner/signature_db.py

import json

DB_PATH = "database/signatures.json"


def load_signatures():

    with open(DB_PATH, "r") as file:
        data = json.load(file)

    return data["malware_hashes"]


def add_signature(new_hash):

    new_hash = new_hash.strip().lower()

    with open(DB_PATH, "r") as file:
        data = json.load(file)

    existing_hashes = [
        h.lower()
        for h in data["malware_hashes"]
    ]

    if new_hash not in existing_hashes:
        data["malware_hashes"].append(new_hash)

    with open(DB_PATH, "w") as file:
        json.dump(data, file, indent=4)