# from fastapi import APIRouter, Depends, HTTPException
# from models.schema_models.item_model import ItemModel


# router = APIRouter(
#     prefix="/items",
#     tags=["items"],
#     responses={404: {"description": "Not found"}},
# )


# fake_items_db = {"plumbus": {"name": "Plumbus"}, "gun": {"name": "Portal Gun"}}


# @router.get("/")
# async def read_items():
#     return fake_items_db


# @router.get("/{item_id}")
# async def read_item(item_id: str):
#     all_items = [
#         ItemModel(id=1, name="my item one", item_type="general"),
#         ItemModel(id=2, name="my item two", item_type="common"),
#         ItemModel(id=3, name="my item three", item_type=1),
#     ]
#     return all_items
#     # if item_id not in fake_items_db:
#     #     raise HTTPException(status_code=404, detail="Item not found")
#     # return {"name": fake_items_db[item_id]["name"], "item_id": item_id}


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
