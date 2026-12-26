import os

from dotenv import load_dotenv

# Se carga aquí porque este módulo se importa antes que la conexión a la BD.
load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY", "").strip()
if len(SECRET_KEY) < 32:
    raise RuntimeError(
        "Falta SECRET_KEY (mínimo 32 caracteres) en el archivo .env del backend. "
        'Genera una con: python -c "import secrets; print(secrets.token_urlsafe(48))"'
    )

ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "480"))
