from fastapi import HTTPException
from data_base.fake_db import items
from model.item_model import Item


def create_item(item: Item):
    items.append(item)
    return item


def get_all_items():
    return items


def get_single_item(item_id: int):
    for item in items:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")
