from pydantic import BaseModel
class ItemModel(BaseModel):
    id:str
    name:str
    item_type:str | int