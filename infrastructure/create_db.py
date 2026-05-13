from infrastructure.database import db, Base
import infrastructure.models

Base.metadata.create_all(bind=db)
print("Banco criado")
