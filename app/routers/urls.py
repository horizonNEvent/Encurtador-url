from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
import random
import string
from ..database import get_db
from ..models import ShortenedURL

router = APIRouter(prefix="/api", tags=["urls"])

class URLCreate(BaseModel):
    url: str

class URLResponse(BaseModel):
    original_url: str
    short_code: str
    short_url: str

def generate_short_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

@router.post("/shorten", response_model=URLResponse)
def shorten_url(url_data: URLCreate, db: Session = Depends(get_db)):
    short_code = generate_short_code()

    while db.query(ShortenedURL).filter(ShortenedURL.short_code == short_code).first():
        short_code = generate_short_code()

    db_url = ShortenedURL(
        original_url = url_data.url,
        short_code=short_code
    )

    db.add(db_url)
    db.commit()
    db.refresh(db_url)

    return URLResponse(
        original_url=db_url.original_url,
        short_code=db_url.short_code,
        short_url=f"http://localhost:8000/{db_url.short_code}"
    )