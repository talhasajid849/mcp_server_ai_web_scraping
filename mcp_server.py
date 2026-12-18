# Create AI Webscraping tool

# Step 1: Search the web

import asyncio
import json
import os
from dotenv import load_dotenv
import httpx
from utils import clean_html_to_txt

load_dotenv()  # Load variables from .env

query = "apple inc"
SERPER_URL="https://google.serper.dev/search"



async def search_web(query: str) -> dict | None:
    payload = {"q": query, "num": 2}
    headers = {
        'X-API-KEY': os.getenv("SERPER_API_KEY"),
        'Content-Type': 'application/json'
    }
    async with httpx.AsyncClient() as client:
        reponse = await client.post(
            SERPER_URL, headers=headers, json=payload, timeout=30.0
        )
        reponse.raise_for_status()
        return reponse.json()



result = asyncio.run(search_web("MCP server"))
print(result)


# Step 2: Open Official Documentation

async def fetch_url(url: str):
    #client
    async with httpx.AsyncClient() as client:
        # hit request to the url
        response = await client.post(url, timeout=30.0) 
        cleaned_reponse = clean_html_to_txt(response.text)
        return cleaned_reponse

