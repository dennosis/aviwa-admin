from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from routers import (
    art_generation_pictorial_router,
    art_generation_router,
    art_generation_sculptural_router,
    art_image_router,
    art_router,
    art_tag_category_router,
    art_tag_item_router,
    art_tag_router,
    artist_collection_router,
    artist_image_router,
    artist_router,
    artist_tag_category_router,
    artist_tag_item_router,
    artist_tag_router,
    health,
)
from core.error_handler import handle_exception
from core.logging import logger
from core.constants import LogCode
from core.database import init_db, close_db
from core.logging import setup_logging

setup_logging()


@asynccontextmanager
async def lifespan(_: FastAPI):

    init_db()

    logger.warning(
        code=LogCode.APPLICATION_RUNNING, message="Application is up and running."
    )

    yield

    logger.warning(
        code=LogCode.APPLICATION_SHUTDOWN, message="Application is shutting down"
    )

    close_db()


app = FastAPI(title="Avw admin", redirect_slashes=False, lifespan=lifespan)
app.exception_handlers.pop(RequestValidationError, None)


@app.exception_handler(Exception)
async def generic_exception_handler(_, exc: Exception):
    return handle_exception(exc)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, include_in_schema=False)
app.include_router(art_generation_pictorial_router.router)
app.include_router(art_generation_router.router)
app.include_router(art_generation_sculptural_router.router)
app.include_router(art_image_router.router)
app.include_router(art_router.router)
app.include_router(art_tag_category_router.router)
app.include_router(art_tag_item_router.router)
app.include_router(art_tag_router.router)
app.include_router(artist_collection_router.router)
app.include_router(artist_image_router.router)
app.include_router(artist_router.router)
app.include_router(artist_tag_category_router.router)
app.include_router(artist_tag_item_router.router)
app.include_router(artist_tag_router.router)
