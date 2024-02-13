from fastapi import APIRouter, Depends, HTTPException
from datetime import datetime

# from models.schema_models.item_model import ItemModel


router = APIRouter(
    prefix="/inv",
    tags=["inventory"],
    responses={404: {"description": "Not found"}},
)


# Get the current date and time as a string
current_datetime_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

fake_items_db = {
    "status": 200,
    "message": "success",
    "inventory": [
        {
            "name": "inventory 1",
            "description": "Description of inventory 1.",
            "created_at": current_datetime_str,
            "updated_at": current_datetime_str,
        },
        {
            "name": "inventory 2",
            "description": "Description of inventory 2.",
            "created_at": current_datetime_str,
            "updated_at": current_datetime_str,
        },
        {
            "name": "inventory 3",
            "description": "Description of inventory 3.",
            "created_at": current_datetime_str,
            "updated_at": current_datetime_str,
        },
    ],
}


@router.get("/")
async def read_inventory():
    return fake_items_db


# @router.get("/{item_id}")
# async def read_item(item_id: str):
#     all_items = [
#         ItemModel(id=1, name="my item one", item_type="general"),
#         ItemModel(id=2, name="my item two", item_type="common"),
#         ItemModel(id=3, name="my item three", item_type=1),
#     ]
#     return []
#     if item_id not in fake_items_db:
#         raise HTTPException(status_code=404, detail="Item not found")
#     return {"name": fake_items_db[item_id]["name"], "item_id": item_id}


# @router.put(
#     "/{item_id}",
#     tags=["custom"],
#     responses={403: {"description": "Operation forbidden"}},
# )
# async def update_item(item_id: str, updated_item: ItemModel):
#     if item_id != "plumbus":
#         raise HTTPException(
#             status_code=403, detail="You can only update the item: plumbus"
#         )
#     # Your update logic goes here using the provided item_id and updated_item
#     return {"item_id": item_id, "name": "The great Plumbus"}
