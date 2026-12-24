from fastapi import Depends
from services.storage_service import StorageService
from services.artist_collection_service import ArtistCollectionService
from services.artist_image_service import ArtistImageService
from services.artist_service import ArtistService
from services.artist_tag_category_service import ArtistTagCategoryService
from services.artist_tag_item_service import ArtistTagItemService
from services.artist_tag_service import ArtistTagService
from services.art_image_service import ArtImageService
from services.art_service import ArtService
from services.art_tag_category_service import ArtTagCategoryService
from services.art_tag_item_service import ArtTagItemService
from services.art_tag_service import ArtTagService
from services.art_generation_pictorial_service import (
    ArtGenerationPictorialService,
)
from services.art_generation_sculptural_service import (
    ArtGenerationSculpturalService,
)
from services.art_generation_service import (
    ArtGenerationService,
)
from dependencies.repositories import (
    get_storage_repository,
    get_artist_collection_repository,
    get_artist_image_repository,
    get_artist_repository,
    get_artist_tag_category_repository,
    get_artist_tag_item_repository,
    get_artist_tag_repository,
    get_art_image_repository,
    get_art_repository,
    get_art_tag_category_repository,
    get_art_tag_item_repository,
    get_art_tag_repository,
    get_art_generation_pictorial_repository,
    get_art_generation_sculptural_repository,
    get_art_generation_repository,
)


def get_storage_service(
    repo=Depends(get_storage_repository),
):
    return StorageService(repo)


def get_artist_collection_service(
    repo=Depends(get_artist_collection_repository),
):
    return ArtistCollectionService(repo)


def get_artist_image_service(
    repo=Depends(get_artist_image_repository),
):
    return ArtistImageService(repo)


def get_artist_service(
    repo=Depends(get_artist_repository),
):
    return ArtistService(repo)


def get_artist_tag_category_service(
    repo=Depends(get_artist_tag_category_repository),
):
    return ArtistTagCategoryService(repo)


def get_artist_tag_item_service(
    repo=Depends(get_artist_tag_item_repository),
):
    return ArtistTagItemService(repo)


def get_artist_tag_service(
    repo=Depends(get_artist_tag_repository),
):
    return ArtistTagService(repo)


def get_art_image_service(
    repo=Depends(get_art_image_repository),
):
    return ArtImageService(repo)


def get_art_service(
    repo=Depends(get_art_repository),
):
    return ArtService(repo)


def get_art_tag_category_service(
    repo=Depends(get_art_tag_category_repository),
):
    return ArtTagCategoryService(repo)


def get_art_tag_item_service(
    repo=Depends(get_art_tag_item_repository),
):
    return ArtTagItemService(repo)


def get_art_tag_service(
    repo=Depends(get_art_tag_repository),
):
    return ArtTagService(repo)


def get_art_generation_pictorial_service(
    repo=Depends(get_art_generation_pictorial_repository),
):
    return ArtGenerationPictorialService(repo)


def get_art_generation_sculptural_service(
    repo=Depends(get_art_generation_sculptural_repository),
):
    return ArtGenerationSculpturalService(repo)


def get_art_generation_service(
    repo=Depends(get_art_generation_repository),
):
    return ArtGenerationService(repo)
