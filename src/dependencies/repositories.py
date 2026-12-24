from sqlalchemy.orm import Session
from fastapi import Depends
from core.database import get_db
from repositories.storage_repository import StorageRepository
from repositories.artist_collection_repository import ArtistCollectionRepository
from repositories.artist_image_repository import ArtistImageRepository
from repositories.artist_repository import ArtistRepository
from repositories.artist_tag_category_repository import ArtistTagCategoryRepository
from repositories.artist_tag_item_repository import ArtistTagItemRepository
from repositories.artist_tag_repository import ArtistTagRepository
from repositories.art_image_repository import ArtImageRepository
from repositories.art_repository import ArtRepository
from repositories.art_tag_category_repository import ArtTagCategoryRepository
from repositories.art_tag_item_repository import ArtTagItemRepository
from repositories.art_tag_repository import ArtTagRepository
from repositories.art_generation_pictorial_repository import (
    ArtGenerationPictorialRepository,
)
from repositories.art_generation_sculptural_repository import (
    ArtGenerationSculpturalRepository,
)
from repositories.art_generation_repository import (
    ArtGenerationRepository,
)


def get_storage_repository(db: Session = Depends(get_db)):
    return StorageRepository(db)


def get_artist_collection_repository(db: Session = Depends(get_db)):
    return ArtistCollectionRepository(db)


def get_artist_image_repository(db: Session = Depends(get_db)):
    return ArtistImageRepository(db)


def get_artist_repository(db: Session = Depends(get_db)):
    return ArtistRepository(db)


def get_artist_tag_category_repository(db: Session = Depends(get_db)):
    return ArtistTagCategoryRepository(db)


def get_artist_tag_item_repository(db: Session = Depends(get_db)):
    return ArtistTagItemRepository(db)


def get_artist_tag_repository(db: Session = Depends(get_db)):
    return ArtistTagRepository(db)


def get_art_image_repository(db: Session = Depends(get_db)):
    return ArtImageRepository(db)


def get_art_repository(db: Session = Depends(get_db)):
    return ArtRepository(db)


def get_art_tag_category_repository(db: Session = Depends(get_db)):
    return ArtTagCategoryRepository(db)


def get_art_tag_item_repository(db: Session = Depends(get_db)):
    return ArtTagItemRepository(db)


def get_art_tag_repository(db: Session = Depends(get_db)):
    return ArtTagRepository(db)


def get_art_generation_pictorial_repository(db: Session = Depends(get_db)):
    return ArtGenerationPictorialRepository(db)


def get_art_generation_sculptural_repository(db: Session = Depends(get_db)):
    return ArtGenerationSculpturalRepository(db)


def get_art_generation_repository(db: Session = Depends(get_db)):
    return ArtGenerationRepository(db)
