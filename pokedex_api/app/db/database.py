from sqlmodel import SQLModel, create_engine, Session
from pokedex_api.app.models.user import User
from pokedex_api.app.models.my_pokedex import MyPokedex


DATABASE_URL = "sqlite:///./pokedex.db"

engine = create_engine(
    DATABASE_URL,
    echo=False,
    connect_args={"check_same_thread": False},
)

def crear_tablas() -> None:
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session
