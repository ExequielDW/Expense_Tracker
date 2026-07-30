def schema_user(user) -> dict:
    return {
        "id": str(user["_id"]),
        "username": user["username"],
        "name": user["name"],
        "email": user["email"],
        "disabled": user["disabled"],
        "password": user["password"],
    }


def schema_user_list(users) -> list:
    return [schema_user(user) for user in users]
