from sqlmodel import Session, select
from pokedex_api.app.models.pokedex import PokedexEntry


class PokedexRepository:

    def create(self, session: Session, entry: PokedexEntry):
        session.add(entry)
        session.commit()
        session.refresh(entry)
        return entry

    def get_all_by_user(self, session: Session, user_id: int):
        statement = select(PokedexEntry).where(PokedexEntry.user_id == user_id)
        return session.exec(statement).all()

    def get_by_id(self, session: Session, entry_id: int):
        return session.get(PokedexEntry, entry_id)

    def delete(self, session: Session, entry: PokedexEntry):
        session.delete(entry)
        session.commit()
