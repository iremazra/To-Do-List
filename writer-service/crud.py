from sqlalchemy.orm import Session
import models, schemas

# ToDo oluşturma
def create_todo(db: Session, todo: schemas.ToDoCreate, owner_username: str):
    db_todo = models.ToDo(
        title=todo.title,
        description=todo.description,
        owner_username=owner_username
    )
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo

def get_todos_by_owner(db: Session, owner_username: str):
    return db.query(models.ToDo).filter(models.ToDo.owner_username == owner_username).all()


def update_todo(db: Session, todo_id: int, todo_update: schemas.ToDoCreate, owner_username: str):
    db_todo = db.query(models.ToDo).filter(models.ToDo.id == todo_id, models.ToDo.owner_username == owner_username).first()
    if not db_todo:
        return None
    db_todo.title = todo_update.title  # type: ignore
    db_todo.description = todo_update.description  # type: ignore
    db.commit()
    db.refresh(db_todo)
    return schemas.ToDoOut.from_orm(db_todo)

# ToDo silme
def delete_todo(db: Session, todo_id: int, owner_username: str):
    db_todo = db.query(models.ToDo).filter(models.ToDo.id == todo_id, models.ToDo.owner_username == owner_username).first()
    if not db_todo:
        return None
    deleted_todo = db_todo  # Silmeden önce referansı al
    db.delete(db_todo)
    db.commit()
    return deleted_todo


