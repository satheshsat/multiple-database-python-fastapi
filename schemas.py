from pydantic import BaseModel, ConfigDict
from typing import Optional

class ItemBase(BaseModel):
    name: str
    description: Optional[str] = None

class ItemCreate(ItemBase):
    pass

class ItemUpdate(ItemBase):
    pass

class ItemSQL(ItemBase):
    id: int
    
    model_config = ConfigDict(from_attributes=True)

class ItemMongo(ItemBase):
    id: str
    
    model_config = ConfigDict(from_attributes=True)
