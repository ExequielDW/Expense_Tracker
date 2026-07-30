from fastapi import APIRouter, HTTPException, status, Depends
from services.transc_services import (
    validate_transaction,
    search_transaction,
    schema_transaction,
    schema_list_transaction,
)
from models.transaction import Transaction
from models.user import User
from services.auth_services import current_user
from database.client import db_client
from bson import ObjectId

# router de transacciones
router = APIRouter(
    prefix="/transactions",
    tags=["transactions"],
    responses={404: {"description": "Not found"}},
)


@router.post("/", response_model=Transaction, status_code=status.HTTP_201_CREATED)
async def create_transaction(
    transaccion: Transaction, user: User = Depends(current_user)
):
    transaction = db_client.tracker.transactions.find_one(
        {"title": transaccion.title, "owner": str(user.id)}
    )
    if transaction:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="La transacción ya existe"
        )
    transaccion.owner = str(user.id)
    transaction_dict = validate_transaction(transaccion)
    id_transaction = db_client.tracker.transactions.insert_one(
        transaction_dict
    ).inserted_id
    nueva_transaccion = schema_transaction(
        db_client.tracker.transactions.find_one({"_id": id_transaction})
    )
    return Transaction(**nueva_transaccion)


@router.get("/{transaction_id}", response_model=Transaction)
async def get_transaction(transaction_id: str, user: User = Depends(current_user)):
    transaction = search_transaction("_id", ObjectId(transaction_id))
    if transaction is None or transaction.owner != str(user.id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Transacción no encontrada"
        )
    return transaction


@router.get("/", response_model=list[Transaction])
async def get_transactions(user: User = Depends(current_user)):
    transactions = db_client.tracker.transactions.find({"owner": str(user.id)})
    return schema_list_transaction(transactions)
