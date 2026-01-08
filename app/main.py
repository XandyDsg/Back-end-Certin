from fastapi import FastAPI
from app.database.session import engine
from app.database.base import Base
from app.routers import evento_router
from app.routers import Certificate
from app.routers import auth


from app.routers import auth, users

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Certin API", version="1.0.0")

app.include_router(auth.router)
app.include_router(users.router)

@app.get("/")
def root():
    return {"status": "Certin API rodando"}

app.include_router(auth.router)
app.include_router(evento_router.router)
app.include_router(Certificate.router)

