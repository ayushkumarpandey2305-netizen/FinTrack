from schema import Subscription
from datetime import datetime

def add_subscription(session):
    name = input("Service Name: ")
    amount = float(input("Amount: "))
    date_input = input("Renewal Date (YYYY-MM-DD): ")

    sub = Subscription(
        service=name,
        cost=amount,
        renewal=datetime.strptime(date_input, "%Y-%m-%d").date()
    )

    session.add(sub)
    session.commit()
    print("Subscription added.")


def list_subscriptions(session):
    subs = session.query(Subscription).all()

    for s in subs:
        print(f"{s.id} | {s.service} | ₹{s.cost} | {s.renewal}")
