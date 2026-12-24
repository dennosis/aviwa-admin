from typing import List
from fastapi import APIRouter, status, Depends
from controllers.artist_controller import ArtistController
from schemas.artist_schema import (
    ArtistCreate,
    ArtistUpdate,
    ArtistResponse,
)
from dependencies.controllers import get_artist_controller

router = APIRouter(prefix="/artist", tags=["Artist"])


@router.get("", response_model=List[ArtistResponse])
def list_items(
    controller: ArtistController = Depends(get_artist_controller),
):
    return controller.list()


@router.get("/{item_id}", response_model=ArtistResponse)
def get_item(
    item_id: int,
    controller: ArtistController = Depends(get_artist_controller),
):
    return controller.get(item_id)


@router.post("", response_model=ArtistResponse, status_code=status.HTTP_201_CREATED)
def create_item(
    data: ArtistCreate,
    controller: ArtistController = Depends(get_artist_controller),
):
    return controller.create(data)


@router.put("/{item_id}", response_model=ArtistResponse)
def update_item(
    item_id: int,
    data: ArtistUpdate,
    controller: ArtistController = Depends(get_artist_controller),
):
    return controller.update(item_id, data)


@router.delete("/{item_id}")
def delete_item(
    item_id: int,
    controller: ArtistController = Depends(get_artist_controller),
):
    return controller.delete(item_id)
