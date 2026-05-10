import os
from src.invoice_parser import extract_supplier_id
from src.supplier_lookup import get_supplier_email


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
READY_FOLDER = os.path.join(BASE_DIR, "Invoices", "ReadyToSend")
CSV_PATH = os.path.join(BASE_DIR, "Data", "suppliers.csv")


def test_parser():
    files = os.listdir(READY_FOLDER)

    pdfs = [f for f in files if f.lower().endswith(".pdf")]

    if not pdfs:
        print("No PDF files found.")
        return

    print("Parsing files:\n")

    for file in pdfs:
        supplier_id = extract_supplier_id(file)

        if supplier_id:
            email = get_supplier_email(supplier_id, CSV_PATH)

            if email:
                print(f"{file} -> {supplier_id} -> {email}")
            else:
                print(f"{file} -> {supplier_id} -> EMAIL NOT FOUND")
        else:
            print(f"{file} -> INVALID")


if __name__ == "__main__":
    test_parser()
