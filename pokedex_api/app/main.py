from fastapi import FastAPI

app = FastAPI(
    title="API Pokédex",
    description="API REST para la gestión de una Pokédex personal",
    version="1.0.0"
)


@app.get("/")
def raiz():

    return {"mensaje": "La API Pokédex está funcionando correctamente"}
