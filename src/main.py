from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.api.routes import auth, items
from src.core.config import settings
from src.core.db import database, metadata, get_engine
from src.core.exceptions import AppException, app_exception_handler


@asynccontextmanager
async def lifespan(app: FastAPI):  # noqa: ARG001
    # Conecta ao banco no startup e desconecta no shutdown.
    await database.connect()
    # Garante que a tabela exista em ambientes locais (em produção preferir Alembic).
    engine = get_engine()
    metadata.create_all(engine)
    try:
        yield
    finally:
        await database.disconnect()


app = FastAPI(title=settings.app_name, lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(items.router)

app.add_exception_handler(AppException, app_exception_handler)


@app.get("/health", tags=["infra"])
async def healthcheck() -> dict[str, str]:
    return {"status": "ok"}
