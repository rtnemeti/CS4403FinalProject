from jose import jwt, JWTError

SECRET_KEY = "super-secret-demo-key"
ALGORITHM = "HS256"


def create_token(user):
    payload = {
        "user_id": user.id,
        "username": user.username,
        "is_admin": user.is_admin
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


def decode_token(token):
    try:
        return jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

    except JWTError:
        return None