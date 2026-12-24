from typing import List
from fastapi import APIRouter, status, Depends
from controllers.artist_tag_category_controller import ArtistTagCategoryController
from schemas.artist_tag_category_schema import (
    ArtistTagCategoryCreate,
    ArtistTagCategoryUpdate,
    ArtistTagCategoryResponse,
)
from dependencies.controllers import get_artist_tag_category_controller

router = APIRouter(prefix="/artist-tag-category", tags=["Artist Tag Category"])


@router.get("", response_model=List[ArtistTagCategoryResponse])
def list_items(
    controller: ArtistTagCategoryController = Depends(
        get_artist_tag_category_controller
    ),
):
    return controller.list()


@router.get("/{item_id}", response_model=ArtistTagCategoryResponse)
def get_item(
    item_id: int,
    controller: ArtistTagCategoryController = Depends(
        get_artist_tag_category_controller
    ),
):
    return controller.get(item_id)


@router.post(
    "", response_model=ArtistTagCategoryResponse, status_code=status.HTTP_201_CREATED
)
def create_item(
    data: ArtistTagCategoryCreate,
    controller: ArtistTagCategoryController = Depends(
        get_artist_tag_category_controller
    ),
):
    return controller.create(data)


@router.put("/{item_id}", response_model=ArtistTagCategoryResponse)
def update_item(
    item_id: int,
    data: ArtistTagCategoryUpdate,
    controller: ArtistTagCategoryController = Depends(
        get_artist_tag_category_controller
    ),
):
    return controller.update(item_id, data)


@router.delete("/{item_id}")
def delete_item(
    item_id: int,
    controller: ArtistTagCategoryController = Depends(
        get_artist_tag_category_controller
    ),
):
    return controller.delete(item_id)
