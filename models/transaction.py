from pydantic import BaseModel


class Transaction(BaseModel):
    id: str | None = None
    title: str
    description: str
    amount: float
    type: str
    category: str
    date: str
    owner: str | None = None
