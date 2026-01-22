from sqlalchemy.orm import Session
from fastapi import HTTPException
from . import models, schemas

def create_dataset(db: Session, dataset: schemas.DatasetCreate):
    obj = models.Dataset(**dataset.dict())
    db.add(obj)
    try:
        db.commit()
    except:
        db.rollback()
        raise HTTPException(status_code=400, detail="Dataset already exists")
    db.refresh(obj)
    return obj

def get_datasets(db: Session):
    return db.query(models.Dataset).all()

def get_dataset(db: Session, dataset_id: int):
    dataset = db.query(models.Dataset).filter(models.Dataset.id == dataset_id).first()
    if not dataset:
        raise HTTPException(status_code=404, detail="Dataset not found")
    return dataset

def add_data_element(db: Session, dataset_id: int, element: schemas.DataElementCreate):
    dataset = get_dataset(db, dataset_id)
    obj = models.DataElement(dataset_id=dataset.id, **element.dict())
    db.add(obj)
    try:
        db.commit()
    except:
        db.rollback()
        raise HTTPException(status_code=400, detail="Duplicate element")
    db.refresh(obj)
    return obj
