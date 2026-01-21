from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any, Optional

from jose import JWTError, jwt

SECRET_KEY = "CAMBIA_ESTO_POR_UNA_CLAVE_SUPER_SECRETA"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


class CredencialesInvalidas(Exception):
    pass


def crear_access_token(data: dict[str, Any], expires_minutes: int | None = None) -> str:
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=expires_minutes if expires_minutes is not None else ACCESS_TOKEN_EXPIRE_MINUTES
    )
    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def verificar_access_token(token: str) -> dict[str, Any]:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError as e:
        raise CredencialesInvalidas(str(e)) from e
def decodificar_token(token: str) -> dict[str, Any]:
    return verificar_access_token(token)


def obtener_username_desde_token(token: str) -> Optional[str]:
    payload = verificar_access_token(token)
    return payload.get("sub")
