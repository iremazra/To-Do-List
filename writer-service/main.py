from fastapi import FastAPI, Depends, HTTPException, Request, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.responses import HTMLResponse, RedirectResponse
from jose import JWTError, jwt
from pydantic import BaseModel
from sqlalchemy.orm import Session
import schemas
import models
import crud
from database import Base,engine,get_db
import hashing

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.post("/todos", response_model=schemas.ToDoOut)
def add_todo(
    todo: schemas.ToDoCreate,
    db: Session = Depends(get_db),
    current_user: str = Depends(hashing.get_current_user)
):
    return crud.create_todo(db=db, todo=todo, owner_username=current_user)

@app.get("/todos", response_model=list[schemas.ToDoOut])
def list_todos(
    db: Session = Depends(get_db),
    current_user: str = Depends(hashing.get_current_user)
):
    return crud.get_todos_by_owner(db, current_user)

@app.put("/todos/{todo_id}", response_model=schemas.ToDoOut)
def update_todo(
    todo_id: int,
    todo_update: schemas.ToDoCreate,
    db: Session = Depends(get_db),
    current_user: str = Depends(hashing.get_current_user)
):
    updated_todo = crud.update_todo(db, todo_id, todo_update, current_user)
    if not updated_todo:
        raise HTTPException(status_code=404, detail="ToDo not found or not authorized")
    return updated_todo

@app.delete("/todos/{todo_id}", response_model=schemas.ToDoOut)
def delete_todo(
    todo_id: int,
    db: Session = Depends(get_db),
    current_user: str = Depends(hashing.get_current_user)
):
    deleted_todo = crud.delete_todo(db, todo_id, current_user)
    if not deleted_todo:
        raise HTTPException(status_code=404, detail="ToDo not found or not authorized")
    return deleted_todo