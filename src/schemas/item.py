from datetime import timezone

from pydantic import AwareDatetime, BaseModel, Field


class ItemBase(BaseModel):
    title: str = Field(..., max_length=120)
    description: str | None = None


class ItemCreate(ItemBase):
    pass


class ItemUpdate(ItemBase):
    pass


class ItemOut(ItemBase):
    id: int
    created_at: AwareDatetime = Field(
        default_factory=lambda: AwareDatetime.now(timezone.utc)  # type: ignore[attr-defined]
    )

    class Config:
        from_attributes = True
