import re
import os


def extract_supplier_id(filename):
    name = os.path.splitext(filename)[0]

    match = re.match(r"^([A-Z]+)", name)

    if match:
        return match.group(1)

    return None
