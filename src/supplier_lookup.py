import csv


def get_supplier_email(supplier_id, csv_path):
    with open(csv_path, mode="r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["supplier_id"] == supplier_id:
                return row["email"]

    return None
