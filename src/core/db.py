from datetime import datetime, timezone

from databases import Database
from sqlalchemy import (
    Column,
    DateTime,
    Integer,
    MetaData,
    String,
    Table,
    Text,
    create_engine,
)

from .config import settings

# Metadata compartilhado entre SQLAlchemy e Alembic
metadata = MetaData()

items = Table(
    "items",
    metadata,
    Column("id", Integer, primary_key=True, index=True),
    Column("title", String(length=120), nullable=False, index=True),
    Column("description", Text, nullable=True),
    Column(
        "created_at",
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    ),
)

database = Database(settings.database_url)


def get_engine():
    """Retorna um engine síncrono apenas para uso do Alembic/CLI."""
    return create_engine(settings.database_url.replace("+aiosqlite", ""))
