class FinanceAnalyzer:
    def __init__(self, repository):
        self.repository = repository

    def total_balance(self):
        transactions = self.repository.list_all()
        total = 0
        for t in transactions:
            total += t.amount
        return total

    def total_expenses(self):
        transactions = self.repository.list_all()
        total = 0
        for t in transactions:
            if t.amount < 0:
                total += t.amount
        return total

    def total_income(self):
        transactions = self.repository.list_all()
        total = 0
        for t in transactions:
            if t.amount > 0:
                total += t.amount
        return total

    def transaction_count(self):
        transactions = self.repository.list_all()
        return len(transactions)

    def expenses_by_category(self, category):
        transactions = self.repository.list_all()
        result = []
        for t in transactions:
            if t.category == category:
                result.append(t)
        return result

    def largest_expense(self):
        transactions = self.repository.list_all()
        largest_expense = None

        for t in transactions:
            if t.amount < 0:
                if largest_expense is None or t.amount < largest_expense:
                    largest_expense = t.amount

        return largest_expense

    def average_expense(self):
        transactions = self.repository.list_all()
        expenses = [t.amount for t in transactions if t.amount < 0]
        if not expenses:
            return 0
        return round(sum(expenses) / len(expenses), 2)

    def monthly_summary(self):
        transactions = self.repository.list_all()
        monthly_summary = {}
        for t in transactions:
            month_key = f"{t.date.year}-0{t.date.month:02d}"
            if month_key not in monthly_summary:
                monthly_summary[month_key] = 0
            monthly_summary[month_key] += t.amount

        return monthly_summary

    def spending_trend(self):
        transactions = self.repository.list_all()
        spending_trend = {}

        for t in transactions:
            if t.amount < 0:
                month_key = f"{t.date.year}-{t.date.month:02d}"
                if month_key not in spending_trend:
                    spending_trend[month_key] = 0

                spending_trend[month_key] += t.amount
        return spending_trend

    def cashflow_over_time(self):
        def get_date(transaction):
            return transaction.date

        transactions = self.repository.list_all()
        # ordenar vetor pela data
        transactions.sort(key=get_date)

        cashflow = {}
        balance = 0

        for t in transactions:
            balance += t.amount
            month_key = f"{t.date.year}-{t.date.month:02d}"
            cashflow[month_key] = round(balance, 2)

        return cashflow

    def expense_ratio(self):
        transactions = self.repository.list_all()
        total_expenses = 0

        category_totals = {}
        for t in transactions:
            if t.amount < 0:
                total_expenses += abs(t.amount)

                if t.description not in category_totals:
                    category_totals[t.description] = 0

                category_totals[t.description] += abs(t.amount)

        ratios = {}

        for category, values in category_totals.items():
            ratios[category] = round((values/total_expenses) * 100,2)

        return ratios
