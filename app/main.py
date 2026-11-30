import enum
from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import SessionLocal, engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    models.Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Mini CRM", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/api/requests", status_code=201)
def create(data: schemas.ЗаявкаСоздать, db: Session = Depends(get_db)):
    return crud.create(db, data)


@app.get("/api/requests")
def list_all(
    db: Session = Depends(get_db),
    status: str | None = Query(None),
    q: str | None = Query(None),
):
    return crud.get_all(db, status, q)


@app.get("/api/requests/{rid}")
def get_one(rid: int, db: Session = Depends(get_db)):
    item = crud.get_one(db, rid)
    if item is None:
        raise HTTPException(404, "Заявка не найдена")
    return item


@app.patch("/api/requests/{rid}")
def update(rid: int, data: schemas.ЗаявкаОбновить, db: Session = Depends(get_db)):
    try:
        return crud.update(db, rid, data)
    except KeyError:
        raise HTTPException(404, "Заявка не найдена")
    except PermissionError:
        raise HTTPException(409, "Завершённую заявку изменить нельзя")


@app.delete("/api/requests/{rid}", status_code=204)
def delete(rid: int, db: Session = Depends(get_db)):
    try:
        crud.delete(db, rid)
    except KeyError:
        raise HTTPException(404, "Заявка не найдена")

from pathlib import Path

app.mount("/", StaticFiles(directory=Path(__file__).parent / "static", html=True), name="static")