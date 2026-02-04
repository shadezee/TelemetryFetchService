from fastapi import FastAPI
from src.routes import ROUTER


APP = FastAPI()
APP.include_router(router=ROUTER)
