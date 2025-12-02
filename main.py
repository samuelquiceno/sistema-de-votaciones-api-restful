from fastapi import FastAPI
from APP.Controller import voterController, candidateController, voteController, graficController

app= FastAPI(title="Sistema de Votaciones (prueba tecnica)",
    description="API para gestionar candidatos, votantes y votos con FastAPI + Swagger, la documentacion se realizo mediante pydantic en las clases esquema",
    version="1.0.0",
    contact={
        "name": "Samuel quiceno",
        "email": "samuelstevenquicenocastrillon@gmail.com",
    },
             
             )

# Registrar routers
app.include_router(voterController.router)
app.include_router(candidateController.router)
app.include_router(voteController.router)
app.include_router(graficController.router)
from fastapi import FastAPI


