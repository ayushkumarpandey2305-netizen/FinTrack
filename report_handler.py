from sqlalchemy import text

def generate_category_report(session):
    sql = text("""
        SELECT c.name, SUM(e.amount)
        FROM categories c
        JOIN expenses e
        ON c.id = e.category_id
        GROUP BY c.name
    """)

    results = session.execute(sql)

    print("\nCategory Analytics:")
    for name, total in results:
        print(f"{name} -> ₹{total}")
