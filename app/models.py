from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, Enum, UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from .database import Base

class DataType(enum.Enum):
    string = "string"
    integer = "integer"
    float = "float"
    boolean = "boolean"
    date = "date"

class Dataset(Base):
    __tablename__ = "datasets"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    data_elements = relationship("DataElement", back_populates="dataset", cascade="all, delete")

class DataElement(Base):
    __tablename__ = "data_elements"
    id = Column(Integer, primary_key=True, index=True)
    dataset_id = Column(Integer, ForeignKey("datasets.id"), nullable=False)
    name = Column(String, nullable=False)
    data_type = Column(Enum(DataType), nullable=False)
    is_required = Column(Boolean, default=False)
    is_pii = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    dataset = relationship("Dataset", back_populates="data_elements")
    __table_args__ = (UniqueConstraint("dataset_id", "name"),)
