import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy.orm import Session

from APP.Model.canditate import Candidate

from APP.Model.vote import Vote

def generate_votes_graph(DB: Session):
    """Genera una gráfica de votos por candidato y devuelve la ruta del archivo"""
    # Obtener datos de candidatos y sus votos
    results = (
        DB.query(Candidate.name, Candidate.vote_count)
        .all()
    )

    # Convertir a DataFrame
    df = pd.DataFrame(results, columns=["Candidate", "Votes"])

    df["Votes"] = pd.to_numeric(df["Votes"], errors="coerce").fillna(0)
    # Crear gráfica
    plt.figure(figsize=(8, 6))
    df.plot(kind="bar", x="Candidate", y="Votes", legend=False, color="skyblue")
    plt.title("Votos por Candidato")
    plt.xlabel("Candidato")
    plt.ylabel("Número de Votos")
    plt.xticks(rotation=45)
    plt.tight_layout()

    # Guardar gráfica en archivo temporal
    output_path = "votes_graph.png"
    plt.savefig(output_path)
    plt.close()

    return output_path
