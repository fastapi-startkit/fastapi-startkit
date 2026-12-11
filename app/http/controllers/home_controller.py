class HomeController:
    async def index(self):
        return {"message": "Hello from FastAPI!"}

    async def health(self):
        return {"status": "ok"}
