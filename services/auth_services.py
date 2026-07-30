from models.user import User, UserPW
from database.client import db_client
from fastapi import HTTPException, Depends, status
from fastapi.security import OAuth2PasswordBearer
from services.schema import schema_user
from jose import jwt, JWTError
from pwdlib import PasswordHash
from decouple import config

# Tokebn
oauth2 = OAuth2PasswordBearer(tokenUrl="/usuarios/token")

# keys
SECRET_KEY = config("SECRET_KEY")
ALGORITHM = config("ALGORITHM")
DURACY_MINUTES = int(config("DURACY_MINUTES"))

# contraseñas
crypto = PasswordHash.recommended()


# busqueda
def search_user(field: str, key):
    user = db_client.tracker.users.find_one({field: key})
    if user is None:
        return None
    return User(**schema_user(user))


def search_user_password(field: str, key):
    user = db_client.tracker.users.find_one({field: key})
    if user is None:
        return None
    return UserPW(**schema_user(user))


# validación


def validator_user(user: UserPW):
    if not user.username or not user.name:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Los campos de nombre y usuario no pueden estar vacíos",
        )

    if not user.email or "@" not in user.email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Formato de mail no válido"
        )

    if not user.password or len(user.password) < 6:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="La contraseña no puede tener menos de 6 caracteres",
        )
    user.password = crypto.hash(user.password)
    user_dict = dict(user)
    del user_dict["id"]
    return user_dict


# AUTENTICACION
async def authenticador(token: str = Depends(oauth2)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM]).get("sub")
        if payload is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Credencial inválida o expirada",
            )
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credencial inválida o expirada",
        )
    return search_user("username", payload)


async def current_user(user: User = Depends(authenticador)):
    if user.disabled:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Usuario desactivado"
        )
    return user
