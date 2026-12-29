from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError

from app.api import include_routers
from app.core.errors import ApiError, api_error_handler, validation_error_handler

app = FastAPI(
    docs_url="/api/docs",
    openapi_url="/api/openapi.json",
    redoc_url=None,
    swagger_ui_oauth2_redirect_url="/api/docs/oauth2-redirect",
)
app.add_exception_handler(ApiError, api_error_handler)
app.add_exception_handler(RequestValidationError, validation_error_handler)
include_routers(app)
