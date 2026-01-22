from pydantic import BaseModel
from typing import List, Optional
from enum import Enum
from datetime import datetime

class DataType(str, Enum):
    string = "string"
    integer = "integer"
    float = "float"
    boolean = "boolean"
    date = "date"

class DataElementCreate(BaseModel):
    name: str
    data_type: DataType
    is_required: bool = False
    is_pii: bool = False

class DataElementResponse(DataElementCreate):
    id: int
    created_at: datetime
    class Config:
    	from_attributes = True


class DatasetCreate(BaseModel):
    name: str
    description: Optional[str] = None

class DatasetResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    created_at: datetime
    data_elements: List[DataElementResponse] = []
    class Config:
    	from_attributes = True

