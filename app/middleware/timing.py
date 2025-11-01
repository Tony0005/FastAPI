import time
from typing import Callable
from fastapi import Request, Response


async def timing_middleware(request: Request, call_next: Callable[[Request], Response]) -> Response:
    start = time.perf_counter()
    response = await call_next(request)
    duration_ms = (time.perf_counter() - start) * 1000
    print(f"{request.method} {request.url.path} -> {response.status_code} in {duration_ms:.2f}ms")
    return response
