from datetime import date

from infrastructure.repositories.transaction_repository import TransactionRepository
from infrastructure.database import Session, db, Base
from services.FinanceAnalyzer import FinanceAnalyzer
from domain.transaction import Transaction

session = Session()
repo = TransactionRepository(session)
finance_analyzer = FinanceAnalyzer(repo)


print(finance_analyzer.cashflow_over_time())

