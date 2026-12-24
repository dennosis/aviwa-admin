from typing import List
from fastapi import APIRouter, status, Depends
from controllers.art_generation_sculptural_controller import (
    ArtGenerationSculpturalController,
)
from schemas.art_generation_sculptural_schema import (
    ArtGenerationSculpturalCreate,
    ArtGenerationSculpturalUpdate,
    ArtGenerationSculpturalResponse,
)
from dependencies.controllers import get_art_generation_sculptural_controller

router = APIRouter(
    prefix="/art-generation-sculptural", tags=["Art Generation Sculptural"]
)


@router.get("", response_model=List[ArtGenerationSculpturalResponse])
def list_items(
    controller: ArtGenerationSculpturalController = Depends(
        get_art_generation_sculptural_controller
    ),
):
    return controller.list()


@router.get("/{item_id}", response_model=ArtGenerationSculpturalResponse)
def get_item(
    item_id: int,
    controller: ArtGenerationSculpturalController = Depends(
        get_art_generation_sculptural_controller
    ),
):
    return controller.get(item_id)


@router.post(
    "",
    response_model=ArtGenerationSculpturalResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_item(
    data: ArtGenerationSculpturalCreate,
    controller: ArtGenerationSculpturalController = Depends(
        get_art_generation_sculptural_controller
    ),
):
    return controller.create(data)


@router.put("/{item_id}", response_model=ArtGenerationSculpturalResponse)
def update_item(
    item_id: int,
    data: ArtGenerationSculpturalUpdate,
    controller: ArtGenerationSculpturalController = Depends(
        get_art_generation_sculptural_controller
    ),
):
    return controller.update(item_id, data)


@router.delete("/{item_id}")
def delete_item(
    item_id: int,
    controller: ArtGenerationSculpturalController = Depends(
        get_art_generation_sculptural_controller
    ),
):
    return controller.delete(item_id)
