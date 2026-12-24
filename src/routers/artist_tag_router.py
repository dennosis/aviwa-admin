from typing import List
from fastapi import APIRouter, status, Depends
from controllers.artist_tag_controller import ArtistTagController
from schemas.artist_tag_schema import (
    ArtistTagCreate,
    ArtistTagUpdate,
    ArtistTagResponse,
)
from dependencies.controllers import get_artist_tag_controller

router = APIRouter(prefix="/artist-tag", tags=["Artist Tag"])


@router.get("", response_model=List[ArtistTagResponse])
def list_items(
    controller: ArtistTagController = Depends(get_artist_tag_controller),
):
    return controller.list()


@router.get("/{item_id}", response_model=ArtistTagResponse)
def get_item(
    item_id: int,
    controller: ArtistTagController = Depends(get_artist_tag_controller),
):
    return controller.get(item_id)


@router.post("", response_model=ArtistTagResponse, status_code=status.HTTP_201_CREATED)
def create_item(
    data: ArtistTagCreate,
    controller: ArtistTagController = Depends(get_artist_tag_controller),
):
    return controller.create(data)


@router.put("/{item_id}", response_model=ArtistTagResponse)
def update_item(
    item_id: int,
    data: ArtistTagUpdate,
    controller: ArtistTagController = Depends(get_artist_tag_controller),
):
    return controller.update(item_id, data)


@router.delete("/{item_id}")
def delete_item(
    item_id: int,
    controller: ArtistTagController = Depends(get_artist_tag_controller),
):
    return controller.delete(item_id)
