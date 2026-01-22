from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal, engine
from . import models, schemas, crud

models.Base.metadata.create_all(bind=engine)
app = FastAPI(title="Data Structure Management Service")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/datasets", response_model=schemas.DatasetResponse, status_code=201)
def create_dataset(dataset: schemas.DatasetCreate, db: Session = Depends(get_db)):
    return crud.create_dataset(db, dataset)

@app.get("/datasets", response_model=list[schemas.DatasetResponse])
def list_datasets(db: Session = Depends(get_db)):
    return crud.get_datasets(db)

@app.get("/datasets/{dataset_id}", response_model=schemas.DatasetResponse)
def retrieve_dataset(dataset_id: int, db: Session = Depends(get_db)):
    return crud.get_dataset(db, dataset_id)

@app.post("/datasets/{dataset_id}/elements", response_model=schemas.DataElementResponse, status_code=201)
def add_data_element(dataset_id: int, element: schemas.DataElementCreate, db: Session = Depends(get_db)):
    return crud.add_data_element(db, dataset_id, element)
