from typing import Annotated, Literal

from fastapi import APIRouter, Depends, FastAPI
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.core.db import check_database, get_db
from app.core.errors import ErrorResponse
from app.modules.identity.router import router as identity_router
from app.modules.marketplace.router import router as marketplace_router
from app.modules.shopping.router import router as shopping_router

health_router = APIRouter()


class Health(BaseModel):
    status: Literal["ok"]


@health_router.get("/health", responses={503: {"model": ErrorResponse}})
def health(db: Annotated[Session, Depends(get_db)]) -> Health:
    check_database(db)
    return Health(status="ok")


def include_routers(app: FastAPI) -> None:
    for router in (health_router, identity_router, marketplace_router, shopping_router):
        app.include_router(router, prefix="/api")
