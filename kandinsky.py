import aiohttp
import asyncio
from config import KANDINSKY_API_KEY, KANDINSKY_SECRET_KEY

BASE_URL = "https://api-key.fusionbrain.ai/"

HEADERS = {
    "X-Key": f"Key {KANDINSKY_API_KEY}",
    "X-Secret": f"Secret {KANDINSKY_SECRET_KEY}",
}

async def generate_image(prompt: str) -> str:
    async with aiohttp.ClientSession(headers=HEADERS) as session:
        async with session.get(BASE_URL + "key/api/v1/models") as r:
            models = await r.json()
            model_id = models[0]["id"]

        payload = {
            "type": "GENERATE",
            "numImages": 1,
            "width": 1024,
            "height": 1024,
            "generateParams": {"query": prompt}
        }

        async with session.post(
            BASE_URL + "key/api/v1/text2image/run",
            json={"model_id": model_id, "params": payload}
        ) as r:
            data = await r.json()
            uuid = data["uuid"]

        for _ in range(20):
            await asyncio.sleep(3)
            async with session.get(BASE_URL + f"key/api/v1/text2image/status/{uuid}") as r:
                result = await r.json()
                if result["status"] == "DONE":
                    return result["images"][0]

    return None
