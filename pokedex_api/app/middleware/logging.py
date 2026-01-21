import time
import logging
from starlette.middleware.base import BaseHTTPMiddleware

logging.basicConfig(level=logging.INFO)

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        start = time.time()
        response = await call_next(request)
        duration = time.time() - start

        logging.info(
            f"{request.method} {request.url.path} "
            f"{response.status_code} {round(duration,3)}s"
        )
        return response
