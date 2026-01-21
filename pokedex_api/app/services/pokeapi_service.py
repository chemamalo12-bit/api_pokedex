import httpx
import logging
from typing import Dict, List
from fastapi import HTTPException

logger = logging.getLogger(__name__)


class ErrorPokeAPI(Exception):
    pass


class ServicioPokeAPI:
    BASE_URL = "https://pokeapi.co/api/v2"

    async def get_pokemon(self, identifier: str | int) -> Dict:
        url = f"{self.BASE_URL}/pokemon/{identifier}"

        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.get(url)

            if response.status_code == 404:
                raise ErrorPokeAPI("Pokémon no encontrado")

            response.raise_for_status()
            data = response.json()

            logger.info(f"PokeAPI GET {url} -> {response.status_code}")

            return data

        except httpx.RequestError:
            logger.error("Error de conexión con PokeAPI")
            raise HTTPException(status_code=503, detail="PokeAPI no disponible")

    async def search_pokemon(self, limit: int = 20, offset: int = 0) -> Dict:
        url = f"{self.BASE_URL}/pokemon?limit={limit}&offset={offset}"

        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.get(url)

            response.raise_for_status()
            logger.info(f"PokeAPI SEARCH {url}")

            return response.json()

        except httpx.RequestError:
            raise HTTPException(status_code=503, detail="PokeAPI no disponible")

    async def get_pokemon_by_type(self, type_name: str) -> List[Dict]:
        url = f"{self.BASE_URL}/type/{type_name}"

        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.get(url)

            if response.status_code == 404:
                raise ErrorPokeAPI("Tipo no encontrado")

            response.raise_for_status()
            data = response.json()

            return [
                {
                    "name": p["pokemon"]["name"],
                    "url": p["pokemon"]["url"]
                }
                for p in data["pokemon"]
            ]

        except httpx.RequestError:
            raise HTTPException(status_code=503, detail="PokeAPI no disponible")
