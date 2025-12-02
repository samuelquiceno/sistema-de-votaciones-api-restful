# 🗳️ Sistema de Votaciones con FastAPI

Este proyecto implementa un sistema de votaciones utilizando FastAPI, SQLAlchemy y MySQL.  
Permite gestionar candidatos, votantes y votos, además de generar gráficas de resultados.

---

## 🚀 Requisitos

- Python 3.10+
- MySQL (con una base de datos creada, por ejemplo votaciones_db)
- Virtualenv (opcional pero recomendado)

---

## ⚙️ Instalación y ejecución local

1. Clonar el repositorio:
   git clone https://github.com/tuusuario/sistema-votaciones.git
   cd sistema-votaciones

2. Crear y activar entorno virtual:
   python -m venv .venv
   # Linux/Mac
   source .venv/bin/activate
   # Windows
   .venv\Scripts\activate

3. Instalar dependencias:
   pip install -r requirements.txt

4. Configurar la base de datos:  
   Edita el archivo APP/core/DB.py con tus credenciales de MySQL:
   SQLALCHEMY_DATABASE_URL = "mysql+pymysql://usuario:password@localhost/votaciones_db"

5. Ejecutar migraciones (si usas Alembic):
   alembic upgrade head

6. Levantar el servidor:
   uvicorn APP.main:app --reload

7. Acceder a la documentación interactiva:
   - Swagger UI: http://localhost:8000/docs  
   - ReDoc: http://localhost:8000/redoc

---

## 📌 Endpoints principales

### 👤 Votantes

- Crear votante:
  POST /voters  
  Body:
  {
    "name": "Juan Pérez",
    "email": "juan@example.com"
  }

- Eliminar votante:
  DELETE /voters/{id}

- Listar votantes:
  GET /voters

---

### 🗳️ Candidatos

- Crear candidato:
  POST /candidates  
  Body:
  {
    "name": "María López",
    "party": "Partido Azul"
  }

- Listar candidatos:
  GET /candidates

---

### ✅ Votos

- Registrar voto:
  POST /votes  
  Body:
  {
    "voter_id": 1,
    "candidate_id": 2
  }

- Listar votos:
  GET /votes

---

### 📊 Gráfica de resultados

- Generar gráfica de votos:
  GET /graph/votes

Este endpoint genera una imagen con los resultados de votación (votes_graph.png).

---

## 📝 Notas

- Cada votante solo puede emitir un voto (restricción única en la tabla votos).
- Al eliminar un votante, sus votos asociados también se eliminan automáticamente (gracias a cascade en la relación).
- La columna vote_count en candidatos se actualiza automáticamente al registrar un voto.
- La documentación Swagger se genera automáticamente en /docs y se basa en los schemas Pydantic definidos en APP/Schema.

---

## 👨‍💻 Autor

Proyecto desarrollado por Samuel Steven Quiceno Castrillon como parte de un reto técnico con FastAPI.


verificacion de api con curl
crear votante 
C:\Users\USUARIO>curl -X POST "http://localhost:8000/voters/" -H "Content-Type: application/json" -d "{\"name\": \"Juan Pérez\", \"email\": \"juan@example.com\"}"
{"id":4,"name":"Juan Pérez","email":"juan@example.com","has_voted":false}

INFO:     127.0.0.1:55131 - "POST /voters/ HTTP/1.1" 200 OK
eliminar votante
C:\Users\USUARIO>curl -X DELETE "http://localhost:8000/voters/2"
{"message":"se ha eliminado el votante correctamente"}

INFO:     127.0.0.1:55189 - "DELETE /voters/2 HTTP/1.1" 200 OK

crear candidato
C:\Users\USUARIO>curl -X POST "http://localhost:8000/candidates/" -H "Content-Type: application/json" -d "{\"name\": \"María López\", \"party\": \"Partido Azul\"}"
{"id":3,"name":"María López","party":"Partido Azul"}

INFO:     127.0.0.1:55201 - "POST /candidates/ HTTP/1.1" 200 OK

obtener candidatos
C:\Users\USUARIO>curl "http://localhost:8000/candidates/"
[{"id":1,"name":"petro","party":"conservador"},{"id":2,"name":"alfonso","party":"libertador"},{"id":3,"name":"María López","party":"Partido Azul"}]
INFO:     127.0.0.1:55206 - "GET /candidates/ HTTP/1.1" 200 OK

registrar votos 

C:\Users\USUARIO>curl -X POST "http://localhost:8000/votes/" -H "Content-Type: application/json" -d "{\"voter_id\": 3, \"candidate_id\": 1}"
{"detail":"El votante con id 3 ya ha votado, gracias por participar."}

INFO:     127.0.0.1:55220 - "POST /votes/ HTTP/1.1" 400 Bad Request

obtener votos 

C:\Users\USUARIO>curl "http://localhost:8000/votes/"
[{"id":3,"voter_id":3,"candidate_id":2}] 

INFO:     127.0.0.1:55230 - "GET /votes/ HTTP/1.1" 200 OK

grafica de votos 

C:\Users\USUARIO>curl "http://localhost:8000/votes/graph"
Warning: Binary output can mess up your terminal. Use "--output -" to tell curl to output it to your terminal anyway,
Warning: or consider "--output <FILE>" to save to a file.

C:\Users\USUARIO\Desktop\sistemaDeVotaciones\APP\services\Grafica.py:22: UserWarning: Starting a Matplotlib GUI outside of the main thread will likely fail.
  plt.figure(figsize=(8, 6))
C:\Users\USUARIO\Desktop\sistemaDeVotaciones\.venv\lib\site-packages\pandas\plotting\_matplotlib\core.py:580: UserWarning: Starting a 
Matplotlib GUI outside of the main thread will likely fail.
  fig = self.plt.figure(figsize=self.figsize)
INFO:     127.0.0.1:55247 - "GET /votes/graph HTTP/1.1" 200 OK

