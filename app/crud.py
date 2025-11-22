from app.database.db import new_session
from app.database.models import ShortURL

from sqlalchemy import select


async def add_slug_to_db(
        slug: str,
        long_url: str,
        session
):
    new_slug = ShortURL(
        slug=slug,
        long_url=long_url
    )
    session.add(new_slug)
    await session.commit()


async def get_long_url_by_slug_from_db(
        slug: str,
        session
) -> str | None:
    query = select(ShortURL).filter_by(slug=slug)
    result = await session.execute(query)
    obj = result.scalar_one_or_none()
    return obj.long_url if obj else None


async def get_long_url_and_slug(
        long_url: str,
        session
) -> ShortURL | None:
    query = select(ShortURL).filter_by(long_url=long_url)
    result = await session.execute(query)
    obj = result.scalar_one_or_none()
    return obj if obj else None
