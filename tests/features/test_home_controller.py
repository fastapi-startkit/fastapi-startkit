from tests.test_case import TestCase


class TestHomeController(TestCase):
    async def test_home(self) -> None:
        response = await self.get("/")

        assert response.status_code == 200
        assert response.json() == {"message": "Hello from FastAPI!"}

    async def test_health(self) -> None:
        response = await self.get("/health")

        assert response.status_code == 200
        assert response.json() == {"status": "ok"}
