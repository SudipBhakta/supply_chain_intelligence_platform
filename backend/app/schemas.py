from typing import Literal
from pydantic import BaseModel, ConfigDict

DataType = Literal["text","date", "integer", "float", "boolean"]
SemanticRole= Literal["date","quantity","amount","category","identifier","lead_time","text","other"]

class WorkspaceCreate(BaseModel):
    name:str

class WorkspaceOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str 

class ColumnOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    data_type: DataType
    semantic_role: SemanticRole
    description: str|None
    null_percent: float
    distinct_count: int
    sample_values: list[str]

class ColumnUpdate(BaseModel):
    id:str
    data_type: DataType
    semantic_role: SemanticRole
    description: str

class DataSetOut(BaseModel):
    model_config= ConfigDict(from_attributes=True)
    id:int
    sheet_name: str
    row_count: int
    status: str
    columns: list[ColumnOut]