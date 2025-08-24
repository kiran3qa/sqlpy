from fastapi import FastAPI, Body
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.wsgi import WSGIMiddleware  # 👈 import
from fastapi.responses import FileResponse
import os

try:
    from models.auto_sql import run_sqlcoder
except Exception:
    def run_sqlcoder(prompt: str, max_new_tokens: int = 200) -> str:
        return f"-- MOCK OUTPUT --\n-- Prompt: {prompt}\nSELECT 1;"

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_index():
    return FileResponse(os.path.join(os.path.dirname(__file__), "index.html"))

@app.post("/generate_sql")
async def generate_sql(prompt: str = Body(...), max_new_tokens: int = Body(200)):
    return {"sql": run_sqlcoder(prompt, max_new_tokens)}

# Wrap FastAPI app for WSGI server
application = WSGIMiddleware(app)

