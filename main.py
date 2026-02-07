import asyncio
from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel
from typing import List
from models import URLItem
import monitor
import os
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic
    task = asyncio.create_task(periodic_check())
    yield
    # Shutdown logic
    task.cancel()

app = FastAPI(lifespan=lifespan)

async def periodic_check():
    while True:
        monitor.check_pages()
        try:
            interval = int(os.getenv("CHECK_INTERVAL", 60))
        except (ValueError, TypeError):
            interval = 60
        await asyncio.sleep(interval)

@app.post("/urls/", response_model=dict)
async def add_monitored_url(item: URLItem):
    if monitor.add_url(item.url):
        return {"message": f"URL {item.url} added to monitoring list."}
    else:
        raise HTTPException(status_code=400, detail="URL already monitored.")

@app.delete("/urls/", response_model=dict)
async def remove_monitored_url(item: URLItem):
    if monitor.remove_url(item.url):
        return {"message": f"URL {item.url} removed from monitoring list."}
    else:
        raise HTTPException(status_code=404, detail="URL not found in monitoring list.")

@app.get("/urls/", response_model=dict)
async def list_monitored_urls():
    return monitor.get_urls()

@app.get("/")
async def root():
    return {"message": "Telegram Notification Page Change Monitor is running."}
