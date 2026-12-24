from typing import List
from fastapi import APIRouter, status, Depends
from controllers.art_tag_controller import ArtTagController
from schemas.art_tag_schema import (
    ArtTagCreate,
    ArtTagUpdate,
    ArtTagResponse,
)
from dependencies.controllers import get_art_tag_controller

router = APIRouter(prefix="/art-tag", tags=["Art Tag"])


@router.get("", response_model=List[ArtTagResponse])
def list_items(
    controller: ArtTagController = Depends(get_art_tag_controller),
):
    return controller.list()


@router.get("/{item_id}", response_model=ArtTagResponse)
def get_item(
    item_id: int,
    controller: ArtTagController = Depends(get_art_tag_controller),
):
    return controller.get(item_id)


@router.post("", response_model=ArtTagResponse, status_code=status.HTTP_201_CREATED)
def create_item(
    data: ArtTagCreate,
    controller: ArtTagController = Depends(get_art_tag_controller),
):
    return controller.create(data)


@router.put("/{item_id}", response_model=ArtTagResponse)
def update_item(
    item_id: int,
    data: ArtTagUpdate,
    controller: ArtTagController = Depends(get_art_tag_controller),
):
    return controller.update(item_id, data)


@router.delete("/{item_id}")
def delete_item(
    item_id: int,
    controller: ArtTagController = Depends(get_art_tag_controller),
):
    return controller.delete(item_id)
