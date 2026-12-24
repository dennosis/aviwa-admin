from typing import List
from fastapi import APIRouter, status, Depends
from controllers.art_tag_item_controller import ArtTagItemController
from schemas.art_tag_item_schema import (
    ArtTagItemCreate,
    ArtTagItemUpdate,
    ArtTagItemResponse,
)
from dependencies.controllers import get_art_tag_item_controller

router = APIRouter(prefix="/art-tag-item", tags=["Art Tag Item"])


@router.get("", response_model=List[ArtTagItemResponse])
def list_items(
    controller: ArtTagItemController = Depends(get_art_tag_item_controller),
):
    return controller.list()


@router.get("/{item_id}", response_model=ArtTagItemResponse)
def get_item(
    item_id: int,
    controller: ArtTagItemController = Depends(get_art_tag_item_controller),
):
    return controller.get(item_id)


@router.post("", response_model=ArtTagItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(
    data: ArtTagItemCreate,
    controller: ArtTagItemController = Depends(get_art_tag_item_controller),
):
    return controller.create(data)


@router.put("/{item_id}", response_model=ArtTagItemResponse)
def update_item(
    item_id: int,
    data: ArtTagItemUpdate,
    controller: ArtTagItemController = Depends(get_art_tag_item_controller),
):
    return controller.update(item_id, data)


@router.delete("/{item_id}")
def delete_item(
    item_id: int,
    controller: ArtTagItemController = Depends(get_art_tag_item_controller),
):
    return controller.delete(item_id)
