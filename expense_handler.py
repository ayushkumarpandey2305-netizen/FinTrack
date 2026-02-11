from schema import Expense
from datetime import datetime

def create_expense(session):
    try:
        name = input("Expense Title: ")
        value = float(input("Amount: "))
        date_input = input("Date (YYYY-MM-DD): ")
        category = int(input("Category ID: "))

        expense = Expense(
            title=name,
            amount=value,
            expense_date=datetime.strptime(date_input, "%Y-%m-%d").date(),
            category_id=category
        )

        session.add(expense)
        session.commit()
        print("Expense saved successfully.")

    except Exception as err:
        session.rollback()
        print("Error occurred:", err)


def edit_expense(session):
    exp_id = int(input("Expense ID to modify: "))
    record = session.get(Expense, exp_id)

    if record:
        record.amount = float(input("New Amount: "))
        session.commit()
        print("Expense updated.")
    else:
        print("Expense not found.")


def remove_expense(session):
    exp_id = int(input("Expense ID to delete: "))
    record = session.get(Expense, exp_id)

    if record:
        session.delete(record)
        session.commit()
        print("Expense removed.")
    else:
        print("Expense not found.")
