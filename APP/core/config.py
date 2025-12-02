from pydantic_settings import BaseSettings
## lo usamos para validar los datos ingresados al sistema y automatizar
# ##conversiones de tipos de datos 

class Settings(BaseSettings):
    APP_NAME: str = "Sistema de votaciones"
    API_PREFIX: str = "/api/v1.0"
    DB_URL: str  ="mysql+pymysql://root:12345@localhost:3306/Votaciones_db"##creamos enlace de concexion a la base de datos

    class Config:
        env_file = ".env"

settings = Settings()