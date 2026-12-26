from datetime import datetime, timedelta, timezone

import bcrypt
from jose import jwt

from app.core.config import ACCESS_TOKEN_EXPIRE_MINUTES, ALGORITHM, SECRET_KEY


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("ascii")


def verify_password(plain_password: str, stored_password: str) -> bool:
    if not stored_password:
        return False

    # Soporta credenciales semilla en texto plano y contraseñas ya hasheadas.
    if stored_password.startswith("$2a$") or stored_password.startswith("$2b$") or stored_password.startswith("$2y$"):
        try:
            return bcrypt.checkpw(plain_password.encode("utf-8"), stored_password.encode("utf-8"))
        except ValueError:  # más de 72 bytes o hash dañado
            return False

    return plain_password == stored_password


def create_access_token(subject: str, extra_data: dict | None = None) -> str:
    payload = {"sub": subject}

    if extra_data:
        payload.update(extra_data)

    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload["exp"] = expire

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
