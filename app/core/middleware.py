import time
import logging

from fastapi import Request

logger = logging.getLogger(__name__)


def execution_time_middleware(request: Request, call_next):
    start_time = time.perf_counter()

    response =  call_next(request)

    process_time = time.perf_counter() - start_time
    process_time_ms = process_time * 1000

    logger.info(
        "%s %s | Status: %s | Duration: %.2f ms",
        request.method,
        request.url.path,
        response.status_code,
        process_time_ms
    )

    response.headers["X-Process-Time"] = f"{process_time_ms:.2f} ms"

    return response
