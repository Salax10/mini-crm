from pydantic import BaseModel, Field, field_validator
from .models import ЗаявкаСтатус


class ЗаявкаСоздать(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    phone: str = Field(min_length=1, max_length=50)
    comment: str = Field(default="", max_length=2000)

    @field_validator("phone")
    @classmethod
    def phone_digits(cls, v: str) -> str:
        if not any(ch.isdigit() for ch in v):
            raise ValueError("в телефоне должна быть хотя бы одна цифра")
        return v


class ЗаявкаОбновить(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=200)
    phone: str | None = Field(default=None, min_length=1, max_length=50)
    comment: str | None = Field(default=None, max_length=2000)
    status: ЗаявкаСтатус | None = None