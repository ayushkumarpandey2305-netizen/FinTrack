from schema import Expense
from datetime import datetime

def search_expenses_by_date(session):
    date_input = input("Enter Date (YYYY-MM-DD): ")
    target_date = datetime.strptime(date_input, "%Y-%m-%d").date()

    records = session.query(Expense).filter_by(expense_date=target_date).all()

    if not records:
        print("No records found.")
        return

    for r in records:
        print(f"{r.id} | {r.title} | ₹{r.amount}")
