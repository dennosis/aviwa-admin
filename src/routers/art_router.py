from typing import List
from fastapi import APIRouter, status, Depends
from controllers.art_controller import ArtController
from schemas.art_schema import (
    ArtCreate,
    ArtUpdate,
    ArtResponse,
)
from dependencies.controllers import get_art_controller

router = APIRouter(prefix="/art", tags=["Art"])


@router.get("", response_model=List[ArtResponse])
def list_items(
    controller: ArtController = Depends(get_art_controller),
):
    return controller.list()


@router.get("/{item_id}", response_model=ArtResponse)
def get_item(
    item_id: int,
    controller: ArtController = Depends(get_art_controller),
):
    return controller.get(item_id)


@router.post("", response_model=ArtResponse, status_code=status.HTTP_201_CREATED)
def create_item(
    data: ArtCreate,
    controller: ArtController = Depends(get_art_controller),
):
    return controller.create(data)


@router.put("/{item_id}", response_model=ArtResponse)
def update_item(
    item_id: int,
    data: ArtUpdate,
    controller: ArtController = Depends(get_art_controller),
):
    return controller.update(item_id, data)


@router.delete("/{item_id}")
def delete_item(
    item_id: int,
    controller: ArtController = Depends(get_art_controller),
):
    return controller.delete(item_id)
