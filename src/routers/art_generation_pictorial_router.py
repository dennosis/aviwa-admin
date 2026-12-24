from typing import List
from fastapi import APIRouter, status, Depends
from controllers.art_generation_pictorial_controller import (
    ArtGenerationPictorialController,
)
from schemas.art_generation_pictorial_schema import (
    ArtGenerationPictorialCreate,
    ArtGenerationPictorialUpdate,
    ArtGenerationPictorialResponse,
)
from dependencies.controllers import get_art_generation_pictorial_controller

router = APIRouter(
    prefix="/art-generation-pictorial", tags=["Art Generation Pictorial"]
)


@router.get("", response_model=List[ArtGenerationPictorialResponse])
def list_items(
    controller: ArtGenerationPictorialController = Depends(
        get_art_generation_pictorial_controller
    ),
):
    return controller.list()


@router.get("/{item_id}", response_model=ArtGenerationPictorialResponse)
def get_item(
    item_id: int,
    controller: ArtGenerationPictorialController = Depends(
        get_art_generation_pictorial_controller
    ),
):
    return controller.get(item_id)


@router.post(
    "",
    response_model=ArtGenerationPictorialResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_item(
    data: ArtGenerationPictorialCreate,
    controller: ArtGenerationPictorialController = Depends(
        get_art_generation_pictorial_controller
    ),
):
    return controller.create(data)


@router.put("/{item_id}", response_model=ArtGenerationPictorialResponse)
def update_item(
    item_id: int,
    data: ArtGenerationPictorialUpdate,
    controller: ArtGenerationPictorialController = Depends(
        get_art_generation_pictorial_controller
    ),
):
    return controller.update(item_id, data)


@router.delete("/{item_id}")
def delete_item(
    item_id: int,
    controller: ArtGenerationPictorialController = Depends(
        get_art_generation_pictorial_controller
    ),
):
    return controller.delete(item_id)
