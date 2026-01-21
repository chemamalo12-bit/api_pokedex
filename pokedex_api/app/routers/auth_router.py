from pokedex_api.app.models.user import User

from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session
from sqlalchemy.exc import IntegrityError

from pokedex_api.app.db.database import get_session
from pokedex_api.app.schemas.auth import RegisterRequest, TokenResponse
from pokedex_api.app.repositories.user_repo import (
    get_user_by_username,
    get_user_by_email,
    create_user,
)
from pokedex_api.app.auth.password import hashear_contrasena, verificar_contrasena
from pokedex_api.app.auth.jwt import crear_access_token

from pokedex_api.app.core.rate_limiter import limiter


router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post(
    "/register",
    response_model=TokenResponse,
    status_code=status.HTTP_201_CREATED,
)
@limiter.limit("5/minute")
def register(
    request: Request,
    data: RegisterRequest,
    session: Session = Depends(get_session),
):
    existente_username = get_user_by_username(session, data.username)
    if existente_username:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="El username ya existe",
        )

    existente_email = get_user_by_email(session, data.email)
    if existente_email:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="El email ya existe",
        )

    hashed = hashear_contrasena(data.password)

    try:
        user = User(
            username=data.username,
            email=data.email,
            hashed_password=hashed,
        )
        user = create_user(session, user)

    except IntegrityError:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Usuario ya existente",
        )

    token = crear_access_token({"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}


@router.post(
    "/login",
    response_model=TokenResponse,
)
@limiter.limit("5/minute")
def login(
    request: Request,
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: Session = Depends(get_session),
):
    user = get_user_by_username(session, form_data.username)

    if not user or not verificar_contrasena(
        form_data.password,
        user.hashed_password,
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = crear_access_token({"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}
