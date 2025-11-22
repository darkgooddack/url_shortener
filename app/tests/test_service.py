
from app.service import generate_slug

async def test_generate_slug(session):
    res = await generate_slug("https://google.com", session)
    assert type(res) is str
    assert len(res) == 6
