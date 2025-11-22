from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import add_slug_to_db, get_long_url_by_slug_from_db, get_long_url_and_slug
from app.exceptions import NoLongUrlFoundError
from app.shortener import generate_random_slug


async def generate_slug(
    long_url: str,
    session: AsyncSession
) -> str:
    obj = await get_long_url_and_slug(long_url, session)
    if obj:
        return obj.slug

    slug = generate_random_slug()
    await add_slug_to_db(slug, long_url, session)
    return slug


async def get_url_by_slug(
    slug: str,
    session: AsyncSession
) -> str | None:
    long_url = await get_long_url_by_slug_from_db(slug, session)
    if not long_url:
        raise NoLongUrlFoundError()
    return long_url
