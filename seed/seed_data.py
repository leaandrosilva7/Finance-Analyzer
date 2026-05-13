from datetime import date, timedelta

import random
from infrastructure.models import TransactionModel
from domain.transaction import Transaction
from infrastructure.repositories.transaction_repository import TransactionRepository
from infrastructure.database import Session

session = Session()
repo = TransactionRepository(session)

def random_date(start,end):
    delta = end - start
    random_days = random.randint(0, delta.days)

    return start + timedelta(days=random_days)

            # se nenhum parâmetro é passado, gera 100
def seed_transactions(qtd = 100):
    date_start = date(2025, 1, 1)
    date_end = date.today()

    description_expense = [
        "Food",
        "Shopping",
        "Leisure",
        "Investments",
        "Construction"
    ]

    description_income = [
        "Salary",
        "Freelance",
        "Bônus",
        "Investments profit"
    ]

    for i in range(qtd):
        if random.random() < 0.7:
            category = "Expense"
            amount = round(random.uniform(-400, -20), 2)
            description = random.choice(description_expense)
        else:
            category = "Income"
            amount = round(random.uniform(200, 7000), 2)
            description = random.choice(description_income)

        category = "Expense" if amount < 0 else "Income"

        transaction = Transaction(
            category=category,
            description=description,
            date=random_date(date_start, date_end),
            amount=amount
        )

        repo.add(transaction)

seed_transactions(100)
