from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Workspace
from app.schemas import WorkspaceCreate, WorkspaceOut

router = APIRouter(prefix="/workspaces", tags=["workspaces"])

@router.post("", response_model= WorkspaceOut)
def create_workspace(body: WorkspaceCreate, db:Session = Depends(get_db)):
    workspace = Workspace(name = body.name)
    db.add(workspace)
    db.commit()
    db.refresh(workspace)
    return workspace

@router.get("", response_model=list[WorkspaceOut])
def list_workspaces(db:Session=Depends(get_db)):
    return db.query(Workspace).order_by(Workspace.id).all()

@router.get("/{workspace_id}",response_model=WorkspaceOut)
def get_workspace(workspace_id: int, db: Session = Depends(get_db)):
    workspace = db.get(Workspace, workspace_id)
    if workspace is None:
        raise HTTPException(404, "Workspace is not found")
    return workspace