from httpx import AsyncClient


async def test_generate_slug(ac: AsyncClient):
    result = await ac.post("/short_url", json={"long_url": "https://google.com"})
    assert result.status_code == 200
