from fastapi import APIRouter, Depends, HTTPException

from ..dependencies import get_token_header

from ..models import item_model

router = APIRouter(
    prefix="/items",
    tags=["items"],
    dependencies=[Depends(get_token_header)],
    responses={404: {"description": "Not found"}},
)


fake_items_db = {"plumbus": {"name": "Plumbus"}, "gun": {"name": "Portal Gun"}}


@router.get("/")
async def read_items():
    return fake_items_db


@router.get("/{item_id}")
async def read_item(item_id: str):
    all_items = [
        item_model.ItemModel(id=1,name="my item one",item_type="general"),
        item_model.ItemModel(id=2,name="my item two",item_type="common"),
        item_model.ItemModel(id=3,name="my item three",item_type="main"),
    ]
    return all_items
    # if item_id not in fake_items_db:
    #     raise HTTPException(status_code=404, detail="Item not found")
    # return {"name": fake_items_db[item_id]["name"], "item_id": item_id}


@router.put(
    "/{item_id}",
    tags=["custom"],
    responses={403: {"description": "Operation forbidden"}},
)
async def update_item(item_id: str, updated_item: item_model.ItemModel):
    if item_id != "plumbus":
        raise HTTPException(
            status_code=403, detail="You can only update the item: plumbus"
        )
    # Your update logic goes here using the provided item_id and updated_item
    return {"item_id": item_id, "name": "The great Plumbus"}
