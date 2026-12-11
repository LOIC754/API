"""Bonus : exercice 2a en séquentiel puis en parallèle avec httpx."""
import asyncio
import time

import httpx

BASE_URL = "https://jsonplaceholder.typicode.com"


async def main():
    async with httpx.AsyncClient(base_url=BASE_URL, timeout=2) as client:
        ids = [u["id"] for u in (await client.get("/users")).raise_for_status().json()]

        # Appels l'un après l'autre
        debut = time.perf_counter()
        for i in ids:
            (await client.get("/todos", params={"userId": i})).raise_for_status()
        print(f"Séquentiel : {time.perf_counter() - debut:.2f} s")

        # Appels lancés en même temps
        debut = time.perf_counter()
        reponses = await asyncio.gather(*(client.get("/todos", params={"userId": i}) for i in ids))
        for r in reponses:
            r.raise_for_status()
        print(f"Parallèle  : {time.perf_counter() - debut:.2f} s")


if __name__ == "__main__":
    asyncio.run(main())
