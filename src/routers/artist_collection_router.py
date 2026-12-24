from typing import List
from fastapi import APIRouter, status, Depends
from controllers.artist_collection_controller import ArtistCollectionController
from schemas.artist_collection_schema import (
    ArtistCollectionCreate,
    ArtistCollectionUpdate,
    ArtistCollectionResponse,
)
from dependencies.controllers import get_artist_collection_controller

router = APIRouter(prefix="/artist-collection", tags=["Artist Collection"])


@router.get("", response_model=List[ArtistCollectionResponse])
def list_items(
    controller: ArtistCollectionController = Depends(get_artist_collection_controller),
):
    return controller.list()


@router.get("/{item_id}", response_model=ArtistCollectionResponse)
def get_item(
    item_id: int,
    controller: ArtistCollectionController = Depends(get_artist_collection_controller),
):
    return controller.get(item_id)


@router.post(
    "", response_model=ArtistCollectionResponse, status_code=status.HTTP_201_CREATED
)
def create_item(
    data: ArtistCollectionCreate,
    controller: ArtistCollectionController = Depends(get_artist_collection_controller),
):
    return controller.create(data)


@router.put("/{item_id}", response_model=ArtistCollectionResponse)
def update_item(
    item_id: int,
    data: ArtistCollectionUpdate,
    controller: ArtistCollectionController = Depends(get_artist_collection_controller),
):
    return controller.update(item_id, data)


@router.delete("/{item_id}")
def delete_item(
    item_id: int,
    controller: ArtistCollectionController = Depends(get_artist_collection_controller),
):
    return controller.delete(item_id)
