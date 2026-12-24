from typing import List
from fastapi import APIRouter, status, Depends
from controllers.art_generation_controller import (
    ArtGenerationController,
)
from schemas.art_generation_schema import (
    ArtGenerationCreate,
    ArtGenerationUpdate,
    ArtGenerationResponse,
)
from dependencies.controllers import get_art_generation_controller

router = APIRouter(prefix="/art-generation", tags=["Art Generation"])


@router.get("", response_model=List[ArtGenerationResponse])
def list_items(
    controller: ArtGenerationController = Depends(get_art_generation_controller),
):
    return controller.list()


@router.get("/{item_id}", response_model=ArtGenerationResponse)
def get_item(
    item_id: int,
    controller: ArtGenerationController = Depends(get_art_generation_controller),
):
    return controller.get(item_id)


@router.post(
    "",
    response_model=ArtGenerationResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_item(
    data: ArtGenerationCreate,
    controller: ArtGenerationController = Depends(get_art_generation_controller),
):
    return controller.create(data)


@router.put("/{item_id}", response_model=ArtGenerationResponse)
def update_item(
    item_id: int,
    data: ArtGenerationUpdate,
    controller: ArtGenerationController = Depends(get_art_generation_controller),
):
    return controller.update(item_id, data)


@router.delete("/{item_id}")
def delete_item(
    item_id: int,
    controller: ArtGenerationController = Depends(get_art_generation_controller),
):
    return controller.delete(item_id)
