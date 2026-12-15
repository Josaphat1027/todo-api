import logging

from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError,  ResponseValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.exceptions import AppException


logger = logging.getLogger(__name__)


def app_exception_handler(
    exc: AppException
):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "code": exc.error_code,
                "message": exc.message
            }
        }
    )


def validation_exception_handler(
  
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=422,
        content={
            "error": {
                "code": "REQUEST_VALIDATON_ERROR",
                "message": "Invalid request data",
            
            }
        }
    )


def response_validation_exception_handler(

    request: Request,

    exc: ResponseValidationError

):

    logger.exception(

        "Response validation error on %s %s",

        request.method,

        request.url.path

    )

    return JSONResponse(

        status_code=500,

        content={

            "error": {

                "code": "RESPONSE_VALIDATION_ERROR",

                "message": "Internal server error"

            }

        }

    )


def http_exception_handler(
    exc: StarletteHTTPException
):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "code": "HTTP_ERROR",
                "message": exc.detail
            }
        },
        headers=exc.headers
    )


def global_exception_handler(
    request: Request,
    exc: Exception
):
    logger.exception(
        "Unhandled exception on %s %s",
        request.method,
        request.url.path
    )

    return JSONResponse(
        status_code=500,
        content={
            "error": {
                "code": "INTERNAL_SERVER_ERROR",
                "message": "An unexpected error occurred"
            }
        }
    )