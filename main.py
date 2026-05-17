from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models, schemas, crud
from database import mysql_engine, postgres_engine, get_mysql_db, get_postgres_db, Base

# Create tables for relational databases
# Note: In production, use migrations (Alembic) instead of create_all
if mysql_engine:
    try:
        Base.metadata.create_all(bind=mysql_engine)
    except Exception as e:
        print(f"Failed to create MySQL tables: {e}")

if postgres_engine:
    try:
        Base.metadata.create_all(bind=postgres_engine)
    except Exception as e:
        print(f"Failed to create PostgreSQL tables: {e}")

app = FastAPI(title="Multiple Database CRUD API", description="API performing CRUD across MySQL, PostgreSQL, and MongoDB")

# --- MySQL Routes ---
@app.post("/mysql/items", response_model=schemas.ItemSQL, tags=["MySQL"])
def create_mysql_item(item: schemas.ItemCreate, db: Session = Depends(get_mysql_db)):
    return crud.create_mysql_item(db=db, item=item)

@app.get("/mysql/items", response_model=List[schemas.ItemSQL], tags=["MySQL"])
def read_mysql_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_mysql_db)):
    return crud.get_mysql_items(db=db, skip=skip, limit=limit)

@app.put("/mysql/items/{item_id}", response_model=schemas.ItemSQL, tags=["MySQL"])
def update_mysql_item(item_id: int, item: schemas.ItemUpdate, db: Session = Depends(get_mysql_db)):
    updated = crud.update_mysql_item(db=db, item_id=item_id, item=item)
    if not updated:
        raise HTTPException(status_code=404, detail="Item not found")
    return updated

@app.delete("/mysql/items/{item_id}", tags=["MySQL"])
def delete_mysql_item(item_id: int, db: Session = Depends(get_mysql_db)):
    deleted = crud.delete_mysql_item(db=db, item_id=item_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message": "Item deleted successfully"}

# --- PostgreSQL Routes ---
@app.post("/postgres/items", response_model=schemas.ItemSQL, tags=["PostgreSQL"])
def create_postgres_item(item: schemas.ItemCreate, db: Session = Depends(get_postgres_db)):
    return crud.create_postgres_item(db=db, item=item)

@app.get("/postgres/items", response_model=List[schemas.ItemSQL], tags=["PostgreSQL"])
def read_postgres_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_postgres_db)):
    return crud.get_postgres_items(db=db, skip=skip, limit=limit)

@app.put("/postgres/items/{item_id}", response_model=schemas.ItemSQL, tags=["PostgreSQL"])
def update_postgres_item(item_id: int, item: schemas.ItemUpdate, db: Session = Depends(get_postgres_db)):
    updated = crud.update_postgres_item(db=db, item_id=item_id, item=item)
    if not updated:
        raise HTTPException(status_code=404, detail="Item not found")
    return updated

@app.delete("/postgres/items/{item_id}", tags=["PostgreSQL"])
def delete_postgres_item(item_id: int, db: Session = Depends(get_postgres_db)):
    deleted = crud.delete_postgres_item(db=db, item_id=item_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message": "Item deleted successfully"}

# --- MongoDB Routes ---
@app.post("/mongo/items", response_model=schemas.ItemMongo, tags=["MongoDB"])
def create_mongo_item(item: schemas.ItemCreate):
    try:
        return crud.create_mongo_item(item=item)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/mongo/items", response_model=List[schemas.ItemMongo], tags=["MongoDB"])
def read_mongo_items(skip: int = 0, limit: int = 100):
    try:
        return crud.get_mongo_items(skip=skip, limit=limit)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.put("/mongo/items/{item_id}", response_model=schemas.ItemMongo, tags=["MongoDB"])
def update_mongo_item(item_id: str, item: schemas.ItemUpdate):
    try:
        updated = crud.update_mongo_item(item_id=item_id, item=item)
        if not updated:
            raise HTTPException(status_code=404, detail="Item not found")
        return updated
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/mongo/items/{item_id}", tags=["MongoDB"])
def delete_mongo_item(item_id: str):
    try:
        deleted = crud.delete_mongo_item(item_id=item_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Item not found")
        return {"message": "Item deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
