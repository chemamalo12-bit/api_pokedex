from passlib.context import CryptContext

_contexto = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hashear_contrasena(contrasena_plana: str) -> str:
    return _contexto.hash(contrasena_plana)


def verificar_contrasena(contrasena_plana: str, contrasena_hash: str) -> bool:
    return _contexto.verify(contrasena_plana, contrasena_hash)

