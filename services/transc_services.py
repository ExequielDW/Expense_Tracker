from models.transaction import Transaction
from fastapi import HTTPException, status
from database.client import db_client


# validación de transacciones
def validate_category(transaccion: Transaction):
    CATEGORIAS = [
        "Alimentación",
        "Transporte",
        "Salud",
        "Educación",
        "Entretenimiento",
        "Salario",
        "Hogar",
        "Servicios",
        "Ropa",
        "Otros",
    ]
    transaccion.category = transaccion.category.capitalize()
    if transaccion.category not in CATEGORIAS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Categoría no válida"
        )


def validate_amount(transaccion: Transaction):
    if transaccion.amount <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El monto debe ser mayor a cero",
        )


def validate_type(transaccion: Transaction):
    TIPOS = ["Ingreso", "Gasto"]
    if transaccion.type not in TIPOS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El tipo de transacción no es válido",
        )


def validate_transaction(transaccion: Transaction):
    validate_category(transaccion)
    validate_amount(transaccion)
    validate_type(transaccion)
    transaction_dict = dict(transaccion)
    del transaction_dict["id"]
    return transaction_dict


# busqueda
def search_transaction(field: str, key):
    transaction = db_client.tracker.transactions.find_one({field: key})
    if transaction is None:
        return None
    return Transaction(**transaction)


# esquemas
def schema_transaction(transaction) -> dict:
    return {
        "id": str(transaction["_id"]),
        "title": transaction["title"],
        "description": transaction["description"],
        "amount": transaction["amount"],
        "type": transaction["type"],
        "category": transaction["category"],
        "date": transaction["date"],
        "owner": str(transaction["owner"]),
    }


def schema_list_transaction(transactions) -> list:
    return [schema_transaction(transaction) for transaction in transactions]
