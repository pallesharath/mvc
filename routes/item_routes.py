from fastapi import APIRouter
from model.item_model import Item
from controllers import item_controllers

router = APIRouter()

@router.post("/items")
def create_item(item: Item):
    return item_controllers.create_item(item)


@router.get("/items")
def get_items():
    return item_controllers.get_all_items()


@router.get("/items/{item_id}")
def get_item(item_id: int):
    return item_controllers.get_single_item(item_id)
