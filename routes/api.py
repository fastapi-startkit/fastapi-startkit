from app.http.controllers.home_controller import HomeController
from fastapi_startkit.fastapi import Router

controller = HomeController()
router = Router()
router.get("/", controller.index)
router.get("/health", controller.health)
