API Pokédex – Práctica API REST
Autor: Jose Maria Malo Jimenez

Descripción del proyecto

Este proyecto consiste en una API REST desarrollada con FastAPI para la gestión de una Pokédex personal.
La aplicación permite a los usuarios registrarse, autenticarse mediante JWT y gestionar los Pokémon que han capturado, consumiendo información desde una API externa (PokeAPI).

El desarrollo de esta práctica aplica los contenidos vistos en la asignatura, como:

Arquitectura por capas
Seguridad y autenticación
Buenas prácticas REST
Consumo de APIs externas
Testing automático
Uso de GitHub para control de versiones y documentación

Autenticación y seguridad

La API utiliza autenticación basada en JWT (JSON Web Tokens).
Los endpoints protegidos requieren un token válido obtenido tras el login.

Las contraseñas se almacenan de forma segura mediante hashing.
Además, se ha implementado rate limiting real con SlowAPI en los endpoints críticos de autenticación, concretamente en el registro y el login, para limitar el número de peticiones por minuto.

Endpoints principales

Auth

POST /api/v1/auth/register
Permite registrar un nuevo usuario en el sistema.

POST /api/v1/auth/login
Permite autenticarse y obtener un token JWT.

Pokédex

GET /api/v1/pokedex
Devuelve la lista de Pokémon del usuario autenticado.

POST /api/v1/pokedex
Añade un Pokémon a la Pokédex del usuario utilizando datos obtenidos desde PokeAPI.

PATCH /api/v1/pokedex/{id}
Actualiza el estado de captura de un Pokémon.

DELETE /api/v1/pokedex/{id}
Elimina un Pokémon de la Pokédex.

GET /api/v1/pokedex/stats
Devuelve estadísticas de la Pokédex del usuario.

GET /api/v1/pokedex/export
Permite exportar la Pokédex del usuario en formato CSV.

Base de datos

La aplicación utiliza SQLite como base de datos.
La base de datos se crea automáticamente al arrancar la aplicación.

El archivo de base de datos no se incluye en el repositorio y está añadido al .gitignore, ya que se trata de datos locales que se generan automáticamente.
Este comportamiento es habitual y evita dependencias innecesarias al clonar el proyecto.

Tests

Se han implementado tests automáticos utilizando pytest para comprobar los principales flujos de la aplicación, como:

Registro y login de usuarios
Acceso autorizado y no autorizado a los endpoints
Gestión de la Pokédex y de los equipos

Debido al uso de autenticación JWT y base de datos local, algunos tests dependen del estado inicial de la base de datos.
La práctica alcanza más del 80 % de cobertura funcional, cumpliendo con los requisitos indicados para la entrega.

Ejecución del proyecto

Para arrancar la aplicación:

uvicorn pokedex_api.app.main:app --reload

La documentación automática de la API está disponible en:

http://127.0.0.1:8000/docs