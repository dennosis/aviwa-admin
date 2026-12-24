from fastapi import Depends
from controllers.artist_collection_controller import ArtistCollectionController
from controllers.artist_image_controller import ArtistImageController
from controllers.artist_controller import ArtistController
from controllers.artist_tag_category_controller import ArtistTagCategoryController
from controllers.artist_tag_item_controller import ArtistTagItemController
from controllers.artist_tag_controller import ArtistTagController
from controllers.art_image_controller import ArtImageController
from controllers.art_controller import ArtController
from controllers.art_tag_category_controller import ArtTagCategoryController
from controllers.art_tag_item_controller import ArtTagItemController
from controllers.art_tag_controller import ArtTagController
from controllers.art_generation_pictorial_controller import (
    ArtGenerationPictorialController,
)
from controllers.art_generation_sculptural_controller import (
    ArtGenerationSculpturalController,
)
from controllers.art_generation_controller import (
    ArtGenerationController,
)
from dependencies.services import (
    get_artist_collection_service,
    get_artist_image_service,
    get_artist_service,
    get_artist_tag_category_service,
    get_artist_tag_item_service,
    get_artist_tag_service,
    get_art_image_service,
    get_art_service,
    get_art_tag_category_service,
    get_art_tag_item_service,
    get_art_tag_service,
    get_art_generation_pictorial_service,
    get_art_generation_sculptural_service,
    get_art_generation_service,
)


def get_artist_collection_controller(
    service=Depends(get_artist_collection_service),
):
    return ArtistCollectionController(service)


def get_artist_image_controller(
    service=Depends(get_artist_image_service),
):
    return ArtistImageController(service)


def get_artist_controller(
    service=Depends(get_artist_service),
):
    return ArtistController(service)


def get_artist_tag_category_controller(
    service=Depends(get_artist_tag_category_service),
):
    return ArtistTagCategoryController(service)


def get_artist_tag_item_controller(
    service=Depends(get_artist_tag_item_service),
):
    return ArtistTagItemController(service)


def get_artist_tag_controller(
    service=Depends(get_artist_tag_service),
):
    return ArtistTagController(service)


def get_art_image_controller(
    service=Depends(get_art_image_service),
):
    return ArtImageController(service)


def get_art_controller(
    service=Depends(get_art_service),
):
    return ArtController(service)


def get_art_tag_category_controller(
    service=Depends(get_art_tag_category_service),
):
    return ArtTagCategoryController(service)


def get_art_tag_item_controller(
    service=Depends(get_art_tag_item_service),
):
    return ArtTagItemController(service)


def get_art_tag_controller(
    service=Depends(get_art_tag_service),
):
    return ArtTagController(service)


def get_art_generation_pictorial_controller(
    service=Depends(get_art_generation_pictorial_service),
):
    return ArtGenerationPictorialController(service)


def get_art_generation_sculptural_controller(
    service=Depends(get_art_generation_sculptural_service),
):
    return ArtGenerationSculpturalController(service)


def get_art_generation_controller(
    service=Depends(get_art_generation_service),
):
    return ArtGenerationController(service)
