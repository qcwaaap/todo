import asyncio
import uvicorn
from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from app.archtool_conf.bundle_project import bundle, create_tables
import app.config as settings

app = FastAPI(title="ToDo API")


@app.get("/", include_in_schema=False)
async def root():
    return RedirectResponse(url="/docs")

_, engine = bundle(app)


@app.on_event("startup")
async def on_startup() -> None:
    await create_tables(engine)


if __name__ == "__main__":
    uvicorn.run(
        "entrypoints.run:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=False,
    )
