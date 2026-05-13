

from domain.transaction import Transaction
from infrastructure.models import TransactionModel

class TransactionRepository:
    def __init__(self, session):
        self.session = session

    def _to_model(self, transaction: Transaction):
        return TransactionModel(
            category = transaction.category,
            description = transaction.description,
            date = transaction.date,
            amount = transaction.amount
        )

    def _to_domain(self, model: TransactionModel):
        return Transaction(
            category=model.category,
            description=model.description,
            date=model.date,
            amount=model.amount
        )

    def add(self, transaction: Transaction):
        model = self._to_model(transaction)
        self.session.add(model)
        self.session.commit()

    def list_all(self):
        models = self.session.query(TransactionModel).all()
        return [self._to_domain(m) for m in models]