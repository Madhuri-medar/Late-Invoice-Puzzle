# The Late Invoice Puzzle : Madhuri Medar

## The problem,in my words
   The challenge focuses on identifying potential issues in purchase order and invoice records used by a finance team.
   The finance team needs a way to identify:
   1.Invoices that are paid after their due dates.
   2.Invoices that remain unpaid even after their due dates.
   3.Suspected duplicate payment records.
   4.Mismatches betweeen invoice details and purchase orders.
The goal is to make these issues easier to identify so that the finance team can review the records and take appropriate action.

## Questions I asked(and the answers), and questions i'd still ask
Questions I considered:

1. Were the purchase order and invoice CSV files provided?
   I could not find the CSV attachments, so I created sample CSV files to develop and test my solution.

2. How can an unpaid invoice be identified?
   I treated an empty payment date as an indication that the invoice is unpaid.

3. How can a late invoice be identified?
   I compared the payment date with the due date. For unpaid invoices, I compared the due date with a reference date.

Questions I'd still ask:

1. Can the original purchase order and invoice datasets be provided?
2. Is there a unique payment transaction ID to help confirm duplicate payments?
3. Can one purchase order have multiple invoices? If yes, should their amounts be checked individually or against the total purchase order amount?

## Assumptions I made
- Since the original CSV attachments were not available to me, I created sample purchase order and invoice datasets.
- I used December 1, 2026, as the reference date for identifying overdue unpaid invoices.
- An empty "Payment_Date" means the invoice is unpaid.
- A payment date later than the due date means the invoice was paid late.
- An unpaid invoice with a due date earlier than the reference date is considered overdue.
- Multiple paid records with the same invoice ID and vendor are treated as suspected duplicate payment records, not confirmed duplicate payments.
- Purchase order matching is based on the purchase order ID, vendor name and invoice amount.

## What I built and How to run it
I built a command-line tool using Python to analyse purchase order and invoice CSV files and identify potential issues.

Main features:

1. Late invoice detection: Identifies invoices that remain unpaid after their due dates and invoices that were paid after their due dates.
2. Suspected duplicate payment detection: Identifies multiple paid records with the same invoice ID and vendor.
3. Purchase order matching: Checks whether each invoice has a corresponding purchase order and whether the vendor name and amount match.

Technologies used:
      1.python
      2.CSV files for storing purchase order and invoice data
      3.python standard libraries:csv,datetime and collections

**project structure**
    late-invoice-puzzle/
├── data/
│   ├── purchase_orders.csv
│   └── invoices.csv
├── output/
└── main.py

How to run:

1. Install Python.
2. Open the project folder in VS Code or a terminal.
3. Make sure both CSV files are inside the "data" folder.
4. Run the following command in the terminal:

python main.py

The program reads the CSV files, performs the checks and displays the three reports in the terminal.

## How I checked it works
I tested the program using the sample purchase order and invoice csv files I created.I checked different scenarios to verify that the program identifies the expected issues
The following scenarios were tested:
- Late invoice detection: Checked unpaid overdue invoices and payments made after due dates.
- Duplicate payment detection: Tested multiple paid records with the same invoice ID and vendor.
- Missing purchase order: Tested an invoice with a non-existing PO ID.
- Vendor mismatch: Tested an invoice with a different vendor name.
- Amount mismatch: Tested an invoice with a different amount.

After testing, I restored the original sample data and verified the program's output.

## How I used AI tools
I used chatGPT as a learning assistant during this challenge to understand the problem, learn python concepts and get guidance while developing and debugging the solution.
I tested the program with different scenarios, reviewed the outputs and worked through the implementation to understand how the solution works.

## What I'd do next time with more time
- Test the solution with the original challenge datasets.
- Add validation for missing fields and invalid data.
- Generate CSV reports for the detected issues.
- Improve duplicate payment detection using unique payment transaction IDs.
- Handle cases where one purchase order has multiple invoices.

## Demo: <link to  a 3-5 minute video>
[Watch the  video]
Link: https://drive.google.com/file/d/1mEOW1EBZocE96lHgsqfofmvW1gZu7xUU/view?usp=sharing
