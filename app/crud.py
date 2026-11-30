from sqlalchemy.orm import Session
from sqlalchemy import or_
from . import models
from .schemas import ЗаявкаСоздать, ЗаявкаОбновить


def get_all(db: Session, status: str | None, q: str | None):
    rows = db.query(models.Заявка)
    if status:
        rows = rows.filter(models.Заявка.status == status)
    if q:
        like = f"%{q}%"
        rows = rows.filter(
            or_(models.Заявка.name.ilike(like), models.Заявка.phone.ilike(like))
        )
    return rows.order_by(models.Заявка.id.desc()).all()


def create(db: Session, data: ЗаявкаСоздать) -> models.Заявка:
    item = models.Заявка(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def get_one(db: Session, rid: int) -> models.Заявка | None:
    return db.query(models.Заявка).filter(models.Заявка.id == rid).first()


def update(db: Session, rid: int, data: ЗаявкаОбновить) -> models.Заявка:
    item = get_one(db, rid)
    if item is None:
        raise KeyError("not_found")
    if item.status == models.ЗаявкаСтатус.done:
        raise PermissionError("completed")
    payload = data.model_dump(exclude_unset=True)
    for k, v in payload.items():
        setattr(item, k, v)
    db.commit()
    db.refresh(item)
    return item


def delete(db: Session, rid: int) -> None:
    item = get_one(db, rid)
    if item is None:
        raise KeyError("not_found")
    db.delete(item)
    db.commit()