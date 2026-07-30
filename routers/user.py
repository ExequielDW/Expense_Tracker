from fastapi import APIRouter, status, Depends, HTTPException
from database.client import db_client
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from decouple import config
from jose import jwt, JWTError
from models.user import User, UserPW
from services.auth_services import (
    search_user_password,
    validator_user,
    current_user,
    crypto,
    DURACY_MINUTES,
    SECRET_KEY,
    ALGORITHM,
)
from services.schema import schema_user
from datetime import datetime, timezone, timedelta

# router
router = APIRouter(
    prefix="/usuarios",
    tags=["usuarios"],
    responses={404: {"Error": "Usuarios no encontrados"}},
)


# registro
@router.post("/registro", response_model=User, status_code=status.HTTP_201_CREATED)
async def registr(user: UserPW):
    if search_user_password("email", user.email) is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="El usuario ya existe"
        )
    usuario_validado = validator_user(user)
    id_user = db_client.tracker.users.insert_one(usuario_validado).inserted_id
    new_user = schema_user(db_client.tracker.users.find_one({"_id": id_user}))
    return User(**new_user)


# login
@router.post("/token/login", status_code=status.HTTP_202_ACCEPTED)
async def login(form: OAuth2PasswordRequestForm = Depends()):
    if search_user_password("username", form.username) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado"
        )
    user_db = search_user_password("username", form.username)
    if not crypto.verify(form.password, user_db.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Contraseña incorrecta"
        )
    expire = datetime.now(timezone.utc) + timedelta(minutes=DURACY_MINUTES)
    token_de_acceso = {"sub": user_db.username, "exp": expire}
    return {
        "access_token": jwt.encode(token_de_acceso, SECRET_KEY, algorithm=ALGORITHM),
        "token_type": "Bearer",
    }


# get
@router.get("/", response_model=User, status_code=status.HTTP_200_OK)
async def usersme(user: User = Depends(current_user)):
    return user
