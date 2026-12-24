from typing import List
from fastapi import APIRouter, status, Depends
from controllers.artist_image_controller import ArtistImageController
from schemas.artist_image_schema import (
    ArtistImageCreate,
    ArtistImageUpdate,
    ArtistImageResponse,
)
from dependencies.controllers import get_artist_image_controller

router = APIRouter(prefix="/artist-image", tags=["Artist Image"])


@router.get("", response_model=List[ArtistImageResponse])
def list_items(
    controller: ArtistImageController = Depends(get_artist_image_controller),
):
    return controller.list()


@router.get("/{item_id}", response_model=ArtistImageResponse)
def get_item(
    item_id: int,
    controller: ArtistImageController = Depends(get_artist_image_controller),
):
    return controller.get(item_id)


@router.post(
    "", response_model=ArtistImageResponse, status_code=status.HTTP_201_CREATED
)
def create_item(
    data: ArtistImageCreate,
    controller: ArtistImageController = Depends(get_artist_image_controller),
):
    return controller.create(data)


@router.put("/{item_id}", response_model=ArtistImageResponse)
def update_item(
    item_id: int,
    data: ArtistImageUpdate,
    controller: ArtistImageController = Depends(get_artist_image_controller),
):
    return controller.update(item_id, data)


@router.delete("/{item_id}")
def delete_item(
    item_id: int,
    controller: ArtistImageController = Depends(get_artist_image_controller),
):
    return controller.delete(item_id)
