from fastapi import FastAPI
from routers import user, transaction

app = FastAPI()
app.include_router(user.router)
app.include_router(transaction.router)


@app.get("/")
async def root():
    return {"message": "Bienvenido a la API de transacciones"}
