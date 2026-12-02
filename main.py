import csv
from datetime import datetime
from collections import defaultdict

# File locations
PURCHASE_ORDERS_FILE = "data/purchase_orders.csv"
INVOICES_FILE = "data/invoices.csv"

# Date used to identify invoices that are still overdue
AS_OF_DATE = datetime.strptime("2026-12-01", "%Y-%m-%d").date()


def read_csv_file(file_path):
    """Read a CSV file and return its rows."""
    with open(file_path, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def find_late_invoices(invoices):
    """Identify unpaid overdue invoices and payments made late."""
    late_invoices = []

    for invoice in invoices:
        
        due_date = datetime.strptime(
            invoice["Due_Date"].strip(), "%Y-%m-%d"
        ).date()

        payment_date_text = invoice["Payment_Date"].strip()

        if payment_date_text:
            payment_date = datetime.strptime(
                payment_date_text, "%Y-%m-%d"
            ).date()

            if payment_date > due_date:
                late_invoices.append({
                    "Invoice_ID": invoice["Invoice_ID"],
                    "Vendor": invoice["Vendor"],
                    "Amount": invoice["Amount"],
                    "Reason": "Paid after due date"
                })

        elif due_date < AS_OF_DATE:
            late_invoices.append({
                "Invoice_ID": invoice["Invoice_ID"],
                "Vendor": invoice["Vendor"],
                "Amount": invoice["Amount"],
                "Reason": "Unpaid and overdue"
            })

    return late_invoices


def find_duplicate_payments(invoices):
    """Find invoice IDs with multiple recorded payments."""
    payments = defaultdict(list)

    for invoice in invoices:
        if invoice["Payment_Date"].strip():
            key = (
                invoice["Invoice_ID"].strip().upper(),
                invoice["Vendor"].strip().lower()
            )
            payments[key].append(invoice)

    duplicates = []

    for key, records in payments.items():
        if len(records) > 1:
            duplicates.append({
                "Invoice_ID": key[0],
                "Vendor": records[0]["Vendor"],
                "Payment_Count": len(records),
                "Amount": records[0]["Amount"],
                "Reason": "Multiple payment records for the same invoice"
            })

    return duplicates

def check_po_matching(purchase_orders, invoices):
    """Check whether invoice details match purchase orders."""

    po_records = {po["PO_ID"].strip(): po for po in purchase_orders}

    issues = []



    for invoice in invoices:
        po_id = invoice["PO_ID"].strip()

        if po_id not in po_records:
            issues.append({
                "Invoice_ID": invoice["Invoice_ID"],
                "Reason": "Purchase order not found"
            })
            continue

        po = po_records[po_id]

        if invoice["Vendor"].strip().lower() != po["Vendor"].strip().lower():
            issues.append({
                "Invoice_ID": invoice["Invoice_ID"],
                "Reason": "Vendor mismatch"
            })

        if float(invoice["Amount"]) != float(po["PO_Amount"]):
            issues.append({
                "Invoice_ID": invoice["Invoice_ID"],
                "Reason": "Amount mismatch"
            })

            

    return issues

def main():
    purchase_orders = read_csv_file(PURCHASE_ORDERS_FILE)
    invoices = read_csv_file(INVOICES_FILE)

    late_invoices = find_late_invoices(invoices)
    duplicate_payments = find_duplicate_payments(invoices)
    po_issues = check_po_matching(purchase_orders, invoices)

    print("\n===== LATE INVOICE REPORT =====")

    for invoice in late_invoices:
        print(invoice)

    print("\n===== SUSPECTED DUPLICATE PAYMENTS =====")

    for duplicate in duplicate_payments:
        print(duplicate)

    print("\n===== PURCHASE ORDER MATCHING ISSUES =====")

    for issue in po_issues:
        print(issue)

    print("\nPurchase orders loaded:", len(purchase_orders))
    print("Invoices loaded:", len(invoices))


if __name__ == "__main__":
    main()



