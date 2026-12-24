from typing import List
from fastapi import APIRouter, status, Depends
from controllers.art_tag_category_controller import ArtTagCategoryController
from schemas.art_tag_category_schema import (
    ArtTagCategoryCreate,
    ArtTagCategoryUpdate,
    ArtTagCategoryResponse,
)
from dependencies.controllers import get_art_tag_category_controller

router = APIRouter(prefix="/art-tag-category", tags=["Art Tag Category"])


@router.get("", response_model=List[ArtTagCategoryResponse])
def list_items(
    controller: ArtTagCategoryController = Depends(get_art_tag_category_controller),
):
    return controller.list()


@router.get("/{item_id}", response_model=ArtTagCategoryResponse)
def get_item(
    item_id: int,
    controller: ArtTagCategoryController = Depends(get_art_tag_category_controller),
):
    return controller.get(item_id)


@router.post(
    "", response_model=ArtTagCategoryResponse, status_code=status.HTTP_201_CREATED
)
def create_item(
    data: ArtTagCategoryCreate,
    controller: ArtTagCategoryController = Depends(get_art_tag_category_controller),
):
    return controller.create(data)


@router.put("/{item_id}", response_model=ArtTagCategoryResponse)
def update_item(
    item_id: int,
    data: ArtTagCategoryUpdate,
    controller: ArtTagCategoryController = Depends(get_art_tag_category_controller),
):
    return controller.update(item_id, data)


@router.delete("/{item_id}")
def delete_item(
    item_id: int,
    controller: ArtTagCategoryController = Depends(get_art_tag_category_controller),
):
    return controller.delete(item_id)
