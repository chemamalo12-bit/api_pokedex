from __future__ import annotations

import logging
from typing import Any, Optional

import httpx

logger = logging.getLogger(__name__)


class ErrorPokeAPI(Exception):
    pass


class ServicioPokeAPI:

    def __init__(self, base_url: str = "https://pokeapi.co/api/v2", timeout_s: float = 10.0) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout_s = timeout_s

    async def _get_json(self, ruta: str, params: Optional[dict[str, Any]] = None) -> dict[str, Any]:
        url = f"{self.base_url}{ruta}"

        try:
            async with httpx.AsyncClient(timeout=self.timeout_s) as client:
                respuesta = await client.get(url, params=params)
        except httpx.RequestError as exc:
            logger.exception("Error de red llamando a PokeAPI: %s", exc)
            raise ErrorPokeAPI("No se pudo conectar con PokeAPI") from exc

        if respuesta.status_code == 404:
            raise ErrorPokeAPI("No encontrado en PokeAPI")

        if respuesta.status_code >= 400:
            logger.error("PokeAPI devolvió %s para %s", respuesta.status_code, url)
            raise ErrorPokeAPI("Error de PokeAPI")

        try:
            return respuesta.json()
        except ValueError as exc:
            logger.exception("Respuesta no JSON desde PokeAPI: %s", exc)
            raise ErrorPokeAPI("Respuesta inválida de PokeAPI") from exc

    async def get_pokemon(self, id_o_nombre: str) -> dict[str, Any]:

        return await self._get_json(f"/pokemon/{id_o_nombre}")

    async def search_pokemon(self, limit: int = 20, offset: int = 0) -> dict[str, Any]:

        limit = max(1, min(limit, 200))
        offset = max(0, offset)
        return await self._get_json("/pokemon", params={"limit": limit, "offset": offset})

    async def get_pokemon_by_type(self, tipo: str) -> dict[str, Any]:

        return await self._get_json(f"/type/{tipo}")
