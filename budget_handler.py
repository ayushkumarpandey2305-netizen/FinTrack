from schema import Budget
from sqlalchemy import text

def create_or_update_budget(session):
    month = input("Enter Month (YYYY-MM): ")
    amount = float(input("Enter Budget Limit: "))

    existing = session.query(Budget).filter_by(month=month).first()

    if existing:
        existing.limit = amount
        print("Budget updated.")
    else:
        session.add(Budget(month=month, limit=amount))
        print("Budget created.")

    session.commit()


def verify_budget(session):
    month = input("Enter Month (YYYY-MM): ")

    budget = session.query(Budget).filter_by(month=month).first()

    if not budget:
        print("No budget found.")
        return

    sql = text("""
        SELECT SUM(amount)
        FROM expenses
        WHERE strftime('%Y-%m', expense_date) = :month
    """)

    total = session.execute(sql, {"month": month}).scalar() or 0

    print(f"Spent: ₹{total}")
    print(f"Limit: ₹{budget.limit}")

    if total > budget.limit:
        print("Budget exceeded.")
    else:
        print("Within budget.")
