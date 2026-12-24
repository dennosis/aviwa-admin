from typing import List
from fastapi import APIRouter, status, Depends
from controllers.art_image_controller import ArtImageController
from schemas.art_image_schema import (
    ArtImageCreate,
    ArtImageUpdate,
    ArtImageResponse,
)
from dependencies.controllers import get_art_image_controller

router = APIRouter(prefix="/art-image", tags=["Art Image"])


@router.get("", response_model=List[ArtImageResponse])
def list_items(
    controller: ArtImageController = Depends(get_art_image_controller),
):
    return controller.list()


@router.get("/{item_id}", response_model=ArtImageResponse)
def get_item(
    item_id: int,
    controller: ArtImageController = Depends(get_art_image_controller),
):
    return controller.get(item_id)


@router.post("", response_model=ArtImageResponse, status_code=status.HTTP_201_CREATED)
def create_item(
    data: ArtImageCreate,
    controller: ArtImageController = Depends(get_art_image_controller),
):
    return controller.create(data)


@router.put("/{item_id}", response_model=ArtImageResponse)
def update_item(
    item_id: int,
    data: ArtImageUpdate,
    controller: ArtImageController = Depends(get_art_image_controller),
):
    return controller.update(item_id, data)


@router.delete("/{item_id}")
def delete_item(
    item_id: int,
    controller: ArtImageController = Depends(get_art_image_controller),
):
    return controller.delete(item_id)
