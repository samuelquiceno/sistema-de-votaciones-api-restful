from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from APP.core.config import settings

engine = create_engine(settings.DB_URL, pool_pre_ping=True, future=True)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False, future=True)
Base = declarative_base()

def get_db():
    db = SessionLocal() ##se usara la seccion local para aislar las sesiones de la base de datos
    try:
        yield db
    finally:
        db.close()