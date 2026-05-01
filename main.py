import logging
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.requests import Request
from typing import Dict

# FastAPI instance
app = FastAPI()

# Logger yaratish
logger = logging.getLogger(__name__)

# Request_id uchun formatni belgilash
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(request_id)s - %(message)s")

# Request_id uchun funksiya
def get_request_id(request: Request) -> str:
    return request.headers.get("X-Request-Id")

# FastAPI uchun middleware yaratish
@app.middleware("http")
async def add_request_id_to_log(request: Request, call_next):
    request_id = get_request_id(request)
    if request_id is None:
        request_id = "unknown"
    request.state.request_id = request_id
    response = await call_next(request)
    logger.info(f"Request {request_id} completed")
    return response

# FastAPI uchun endpoint yaratish
@app.get("/hello")
async def hello_world(request: Request) -> Dict[str, str]:
    request_id = request.state.request_id
    logger.info(f"Received request {request_id} for /hello endpoint")
    return {"message": "Hello, World!"}
```

Kodda quyidagilar qo'llangan:

1. FastAPI uchun logger yaratildi.
2. Request_id uchun format belgilandi.
3. Request_id uchun funksiya yaratildi.
4. FastAPI uchun middleware yaratildi, u request_id ni logga qo'shadi.
5. FastAPI uchun endpoint yaratildi, u request_id ni logga qo'shadi.
