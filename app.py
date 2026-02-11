from config import BaseModel, engine, SessionFactory
from schema import Category
from expense_handler import create_expense, edit_expense, remove_expense
from budget_handler import create_or_update_budget, verify_budget
from report_handler import generate_category_report
from search_handler import search_expenses_by_date
from subscription_handler import add_subscription, list_subscriptions

def setup():
    BaseModel.metadata.create_all(engine)

    session = SessionFactory()
    if not session.query(Category).first():
        session.add_all([
            Category(name="Food"),
            Category(name="Travel"),
            Category(name="Shopping"),
            Category(name="Bills")
        ])
        session.commit()
    session.close()

def menu():
    print("\n==== FINTRACK PRO ====")
    print("1. Add Expense")
    print("2. Edit Expense")
    print("3. Delete Expense")
    print("4. Category Analytics")
    print("5. Set / Update Budget")
    print("6. Check Budget")
    print("7. Search by Date")
    print("8. Add Subscription")
    print("9. View Subscriptions")
    print("0. Exit")

def main():
    setup()
    session = SessionFactory()

    while True:
        menu()
        choice = input("Select option: ")

        if choice == "1":
            create_expense(session)
        elif choice == "2":
            edit_expense(session)
        elif choice == "3":
            remove_expense(session)
        elif choice == "4":
            generate_category_report(session)
        elif choice == "5":
            create_or_update_budget(session)
        elif choice == "6":
            verify_budget(session)
        elif choice == "7":
            search_expenses_by_date(session)
        elif choice == "8":
            add_subscription(session)
        elif choice == "9":
            list_subscriptions(session)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")

    session.close()

if __name__ == "__main__":
    main()
