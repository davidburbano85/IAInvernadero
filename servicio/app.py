from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from main import ejecutar_modelo

import traceback


app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200",
        "http://127.0.0.1:4200",
        "https://smartgreenhouse-ecsp.onrender.com"

    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class SolicitudInteligencia(BaseModel):
    invernaderoId: int


@app.post("/ejecutar")
def ejecutar(
    solicitud: SolicitudInteligencia,
    authorization: str | None = Header(default=None)
):

    if not authorization:
        raise HTTPException(
            status_code=401,
            detail="Token de autenticación requerido."
        )

    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Formato de autenticación inválido."
        )

    jwt = authorization.removeprefix("Bearer ").strip()

    if not jwt:
        raise HTTPException(
            status_code=401,
            detail="Token de autenticación vacío."
        )
    import traceback

    try:

        return ejecutar_modelo(
            jwt,
            solicitud.invernaderoId
        )

    except Exception as error:

        print("========== ERROR EN EJECUTAR MODELO ==========")
        print("TIPO:", type(error).__name__)
        print("MENSAJE:", str(error))
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    # try:
        

    #     return ejecutar_modelo(
    #         jwt,
    #         solicitud.invernaderoId
    #     )

    # except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )