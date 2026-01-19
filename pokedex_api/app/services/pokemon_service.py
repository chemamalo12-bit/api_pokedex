from pokedex_api.app.database import pokemons_db
from pokedex_api.app.models import Pokemon

class PokemonService:

    def get_all(self):
        return pokemons_db

    def get_by_id(self, pokemon_id: int):
        for p in pokemons_db:
            if p.id == pokemon_id:
                return p
        return None

    def create(self, pokemon: Pokemon):
        pokemons_db.append(pokemon)
        return pokemon

    def delete(self, pokemon_id: int):
        for p in pokemons_db:
            if p.id == pokemon_id:
                pokemons_db.remove(p)
                return True
        return False
