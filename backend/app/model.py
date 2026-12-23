from datetime import datetime
from sqlalchemy import JSON, Foreignkey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import Base

STATUS_PENDING_REVIEW = 'pending_review'
STATUS_CONFIRMED = "confirmed"

class Workspace(Base):
    __tablename__ = "workspaces"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    created_at: Mapped[datetime]= mapped_column(default = datetime.utcnow)
    datasets: Mapped[list["Dataset"]] = relationship(back_populates="workspace", cascade = "all, delete-orphan")

class Dataset(Base):
    __tablename__ = "datasets"
    id: Mapped[int] = mapped_column(primary_key=True)
    workspace_id: Mapped[int] = mapped_column(ForeignKey("workspaces.id"))
    sheet_name: Mapped[str]
    file_path: Mapped[str]
    row_count: Mapped[int]
    status: Mapped[str]=mapped_column(default = STATUS_PENDING_REVIEW)
    workspace: Mapped[Workspace] = relationship(back_populates="datasets")
    columns: Mapped[list["DatasetColumns"]] = relationship(back_populates = "dataset", cascade = "all, delete-orphan")

class DatasetColumns(Base):
    __tablename__ = "dataset_columns"
    id: Mapped[int] = mapped_column(primary_key = True)
    dataset_id: Mapped[int] = mapped_column(ForeignKey("datasets.id"))
    name : Mapped[str]
    data_type: Mapped[str]
    semantic_role: Mapped[str]
    description: Mapped[str]
    null_percent: Mapped[str]
    distinct_count: Mapped[str]
    sample_values: Mapped[list]=mapped_column(JSON)
    dataset: Mapped[Dataset]= relationship(back_populates="columns")