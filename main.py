from fastapi import FastAPI

from api.router import router
from infrastructure.database import Base, engine


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="E-Commerce Order Service",
    version="1.0.0",
)


app.include_router(router)
