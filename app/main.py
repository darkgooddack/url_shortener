from fastapi import Request

from fastapi import FastAPI, status, Depends, Body
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated
from starlette.responses import RedirectResponse

from contextlib import asynccontextmanager

from app.database.db import engine, get_session
from app.database.models import Base
from app.exceptions import ShortenerBaseError
from app.service import generate_slug, get_url_by_slug


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(
    title="URL Shortener",
    lifespan=lifespan
)


@app.exception_handler(ShortenerBaseError)
async def shortener_base_error_handler(
        request: Request,
        exc: ShortenerBaseError
):
    raise exc.to_http_exception()


@app.post("/short_url", response_model=None)
async def generate_short_url(
    session: Annotated[AsyncSession, Depends(get_session)],
    long_url: str = Body(..., embed=True),
):
    slug = await generate_slug(long_url, session)
    return {"short_url": slug}


@app.get("/{slug}", response_model=None)
async def redirect_to_url(
    session: Annotated[AsyncSession, Depends(get_session)],
    slug: str,
):
    long_url = await get_url_by_slug(slug, session)

    return RedirectResponse(
        url=long_url,
        status_code=status.HTTP_307_TEMPORARY_REDIRECT
    )
