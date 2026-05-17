from sqlalchemy.orm import Session
from bson.objectid import ObjectId
import models, schemas
from database import mongo_collection

# --- MySQL CRUD ---
def get_mysql_items(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.MySQLItem).offset(skip).limit(limit).all()

def create_mysql_item(db: Session, item: schemas.ItemCreate):
    db_item = models.MySQLItem(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def update_mysql_item(db: Session, item_id: int, item: schemas.ItemUpdate):
    db_item = db.query(models.MySQLItem).filter(models.MySQLItem.id == item_id).first()
    if db_item:
        for key, value in item.model_dump(exclude_unset=True).items():
            setattr(db_item, key, value)
        db.commit()
        db.refresh(db_item)
    return db_item

def delete_mysql_item(db: Session, item_id: int):
    db_item = db.query(models.MySQLItem).filter(models.MySQLItem.id == item_id).first()
    if db_item:
        db.delete(db_item)
        db.commit()
        return True
    return False

# --- PostgreSQL CRUD ---
def get_postgres_items(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.PostgresItem).offset(skip).limit(limit).all()

def create_postgres_item(db: Session, item: schemas.ItemCreate):
    db_item = models.PostgresItem(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def update_postgres_item(db: Session, item_id: int, item: schemas.ItemUpdate):
    db_item = db.query(models.PostgresItem).filter(models.PostgresItem.id == item_id).first()
    if db_item:
        for key, value in item.model_dump(exclude_unset=True).items():
            setattr(db_item, key, value)
        db.commit()
        db.refresh(db_item)
    return db_item

def delete_postgres_item(db: Session, item_id: int):
    db_item = db.query(models.PostgresItem).filter(models.PostgresItem.id == item_id).first()
    if db_item:
        db.delete(db_item)
        db.commit()
        return True
    return False

# --- MongoDB CRUD ---
def get_mongo_items(skip: int = 0, limit: int = 100):
    if mongo_collection is None:
        raise Exception("MongoDB not configured.")
    items = mongo_collection.find().skip(skip).limit(limit)
    return [{"id": str(item["_id"]), "name": item["name"], "description": item.get("description")} for item in items]

def create_mongo_item(item: schemas.ItemCreate):
    if mongo_collection is None:
        raise Exception("MongoDB not configured.")
    result = mongo_collection.insert_one(item.model_dump())
    created_item = mongo_collection.find_one({"_id": result.inserted_id})
    return {"id": str(created_item["_id"]), "name": created_item["name"], "description": created_item.get("description")}

def update_mongo_item(item_id: str, item: schemas.ItemUpdate):
    if mongo_collection is None:
        raise Exception("MongoDB not configured.")
    try:
        obj_id = ObjectId(item_id)
    except Exception:
        return None
    mongo_collection.update_one({"_id": obj_id}, {"$set": item.model_dump(exclude_unset=True)})
    updated_item = mongo_collection.find_one({"_id": obj_id})
    if updated_item:
        return {"id": str(updated_item["_id"]), "name": updated_item["name"], "description": updated_item.get("description")}
    return None

def delete_mongo_item(item_id: str):
    if mongo_collection is None:
        raise Exception("MongoDB not configured.")
    try:
        obj_id = ObjectId(item_id)
    except Exception:
        return False
    result = mongo_collection.delete_one({"_id": obj_id})
    return result.deleted_count > 0
