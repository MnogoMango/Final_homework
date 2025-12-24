from sqlalchemy.orm import Session
from models import TodoItem
from schemas import TodoCreate, TodoUpdate

def create_item(db: Session, item: TodoCreate):
    db_item = TodoItem(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def get_items(db: Session):
    return db.query(TodoItem).all()

def get_item(db: Session, item_id: int):
    return db.query(TodoItem).filter(TodoItem.id == item_id).first()

def update_item(db: Session, item_id: int, item: TodoUpdate):
    db_item = get_item(db, item_id)
    if not db_item:
        return None
    for key, value in item.dict().items():
        setattr(db_item, key, value)
    db.commit()
    db.refresh(db_item)
    return db_item

def delete_item(db: Session, item_id: int):
    db_item = get_item(db, item_id)
    if not db_item:
        return None
    db.delete(db_item)
    db.commit()
    return db_item
