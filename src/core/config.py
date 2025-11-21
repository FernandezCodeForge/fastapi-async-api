from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configurações principais da aplicação.

    Os valores podem ser sobrescritos via variáveis de ambiente ou arquivo .env.
    """

    model_config = SettingsConfigDict(env_file=".env", env_encoding="utf-8")

    app_name: str = "FastAPI Async API - DIO"
    app_env: str = "dev"

    database_url: str = "sqlite+aiosqlite:///./dev.db"

    jwt_secret: str = "troque-por-uma-chave-bem-segura"
    jwt_algorithm: str = "HS256"
    jwt_expires_in: int = 3600  # segundos

    cors_origins: list[str] = ["*"]


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
