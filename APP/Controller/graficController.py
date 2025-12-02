from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from APP.core.DB import get_db
from APP.services.Grafica import generate_votes_graph

router = APIRouter(prefix="/votes", tags=["Votes Graph"])

@router.get("/graph")
def votes_graph(DB: Session = Depends(get_db)):
    """Generar y devolver la gráfica de votos por candidato"""
    graph_path = generate_votes_graph(DB)
    return FileResponse(graph_path, media_type="image/png", filename="votes_graph.png")
