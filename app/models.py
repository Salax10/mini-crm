from sqlalchemy import Column, Integer, String, DateTime, Enum
from sqlalchemy.orm import DeclarativeBase
import datetime
import enum


class Base(DeclarativeBase):
    pass


class ЗаявкаСтатус(str, enum.Enum):
    new = "новая"
    in_progress = "в работе"
    done = "завершена"
    cancelled = "отменена"


class Заявка(Base):
    __tablename__ = "requests"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    phone = Column(String(50), nullable=False)
    comment = Column(String(2000), default="")
    created_at = Column(DateTime, default=datetime.datetime.utcnow, nullable=False)
    status = Column(Enum(ЗаявкаСтатус), default=ЗаявкаСтатус.new, nullable=False)