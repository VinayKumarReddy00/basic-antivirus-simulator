from scanner.hash_utils import get_file_hash
from scanner.signature_db import load_signatures


def scan_file(filepath):

    file_hash = get_file_hash(filepath).lower()

    signatures = [
        signature.lower()
        for signature in load_signatures()
    ]

    if file_hash in signatures:
        return True, file_hash

    return False, file_hash