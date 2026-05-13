from domain.category import Category

class Transaction:
    def __init__(self, category: Category, description, date, amount):
        self.category = category
        self.description = description
        self.date = date
        self.amount = amount

    def is_expense(self):
        return self.amount < 0

    def __str__(self):
        return f"Category: {self.category}\nDescription: {self.description}\nDate: {self.date}\nAmount: {self.amount}"

# OBS:
# - Compisição na linha 5 -> category: Category