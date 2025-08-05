from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from . import models
from .database import engine, get_db
from .routers import urls

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

app.include_router(urls.router)

@app.get("/")
def read_root():
    return {'mensagem': "Seja bem vindo ao Encurtador de URL!"}

@app.get("/{short_code}")
def redirect_to_url(short_code: str, db: Session = Depends(get_db)):

    db_url = db.query(models.ShortenedURL).filter(models.ShortenedURL.short_code == short_code).first()
    
    if not db_url:
        raise HTTPException(status_code=404, detail="URL não encontrada")
    
    db_url.clicks += 1
    db.commit()
    
    # Redirecionar para a URL original
    return RedirectResponse(url=db_url.original_url)