from fastapi import APIRouter, Depends, HTTPException, status

from src.core.security import authenticate_user, create_access_token
from src.schemas.auth import LoginIn, TokenOut

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenOut)
async def login(payload: LoginIn) -> TokenOut:
    user = authenticate_user(payload.username, payload.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuário ou senha inválidos.",
        )

    token = create_access_token(subject=payload.username)
    return TokenOut(access_token=token)
