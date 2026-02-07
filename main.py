import asyncio
from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel
from typing import List
from models import URLItem
import monitor
import os
app = FastAPI()

@app.on_event("startup")
async def startup_event():
    asyncio.create_task(periodic_check())

async def periodic_check():
    while True:
        monitor.check_pages()
        time = os.getenv("CHECK_INTERVAL", 60)
        await asyncio.sleep(time)  # Check every 60 seconds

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
