import os
import pandas as pd

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_CSV = os.path.join(SCRIPT_DIR, "raw_orders.csv")
ORGANIZED_CSV = os.path.join(SCRIPT_DIR, "organized_orders.csv")
SUMMARY_TXT = os.path.join(SCRIPT_DIR, "summary_report.txt")


def create_sample_csv(path):
    sample = pd.DataFrame([
        {"OrderID": 102, "Customer": " ahmed ali ", "Category": "electronics", "Amount": 4500},
        {"OrderID": 101, "Customer": "sara hassan", "Category": "Groceries", "Amount": 850},
        {"OrderID": 102, "Customer": " ahmed ali ", "Category": "electronics", "Amount": 4500},
        {"OrderID": 103, "Customer": "omar tarek ", "Category": "ELECTRONICS", "Amount": 3200},
        {"OrderID": 104, "Customer": "mona adel", "Category": "clothing", "Amount": 1200},
        {"OrderID": 105, "Customer": "", "Category": "clothing", "Amount": 0},
    ])
    sample.to_csv(path, index=False)


def run_rpa_workflow():
    if not os.path.exists(RAW_CSV):
        create_sample_csv(RAW_CSV)

    df = pd.read_csv(RAW_CSV)
    df["Customer"] = df["Customer"].fillna("").astype(str).str.strip().str.title()
    df["Category"] = df["Category"].fillna("").astype(str).str.strip().str.title()
    df = df[(df["Customer"] != "") & (df["Amount"] > 0)]
    df = df.drop_duplicates(subset=["OrderID"])
    df = df.sort_values(by=["Category", "Amount"], ascending=[True, False])

    df.to_csv(ORGANIZED_CSV, index=False, encoding="utf-8-sig")

    summary = df.groupby("Category")["Amount"].agg(["count", "sum"]).reset_index()
    with open(SUMMARY_TXT, "w", encoding="utf-8") as f:
        f.write("RPA Automated Orders Summary\n")
        f.write("=" * 35 + "\n")
        f.write(summary.to_string(index=False))
        f.write(f"\n\nTotal Orders: {len(df)}\nTotal Revenue: {df['Amount'].sum()}\n")

    print(df)
    print(f"\nWorkflow completed! Saved '{ORGANIZED_CSV}' and '{SUMMARY_TXT}'.")


if __name__ == "__main__":
    run_rpa_workflow()