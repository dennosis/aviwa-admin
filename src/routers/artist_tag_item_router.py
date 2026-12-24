from typing import List
from fastapi import APIRouter, status, Depends
from controllers.artist_tag_item_controller import ArtistTagItemController
from schemas.artist_tag_item_schema import (
    ArtistTagItemCreate,
    ArtistTagItemUpdate,
    ArtistTagItemResponse,
)
from dependencies.controllers import get_artist_tag_item_controller

router = APIRouter(prefix="/artist-tag-item", tags=["Artist Tag Item"])


@router.get("", response_model=List[ArtistTagItemResponse])
def list_items(
    controller: ArtistTagItemController = Depends(get_artist_tag_item_controller),
):
    return controller.list()


@router.get("/{item_id}", response_model=ArtistTagItemResponse)
def get_item(
    item_id: int,
    controller: ArtistTagItemController = Depends(get_artist_tag_item_controller),
):
    return controller.get(item_id)


@router.post(
    "", response_model=ArtistTagItemResponse, status_code=status.HTTP_201_CREATED
)
def create_item(
    data: ArtistTagItemCreate,
    controller: ArtistTagItemController = Depends(get_artist_tag_item_controller),
):
    return controller.create(data)


@router.put("/{item_id}", response_model=ArtistTagItemResponse)
def update_item(
    item_id: int,
    data: ArtistTagItemUpdate,
    controller: ArtistTagItemController = Depends(get_artist_tag_item_controller),
):
    return controller.update(item_id, data)


@router.delete("/{item_id}")
def delete_item(
    item_id: int,
    controller: ArtistTagItemController = Depends(get_artist_tag_item_controller),
):
    return controller.delete(item_id)
