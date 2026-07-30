from pydantic import BaseModel


class User(BaseModel):
    id: str | None = None
    username: str
    name: str
    email: str
    disabled: bool


class UserPW(User):
    password: str
