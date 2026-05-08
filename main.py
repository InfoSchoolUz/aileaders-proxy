from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import httpx

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/check")
async def check(request: Request):
    body = await request.json()
    pinfl = body.get("pinfl")
    cookies = body.get("cookies", {})
    
    cookie_str = "; ".join(
        [f"{k}={v}" for k, v in cookies.items()]
    )
    
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            f"https://aileaders.uz/api/v1/check/certificates?pinfl={pinfl}",
            headers={
                "cookie": cookie_str,
                "accept": "*/*",
                "referer": "https://aileaders.uz/auth/login/check",
                "user-agent": "Mozilla/5.0"
            },
            timeout=20
        )
        return resp.json()

@app.get("/")
def root():
    return {"status": "ok"}
