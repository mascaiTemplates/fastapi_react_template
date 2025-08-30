from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from backend.app.core.config import settings
from backend.app.db.session import get_db
from backend.app.models.search import SearchRequest
from backend.app.schemas.search import SearchRequestCreate, SearchRequestRead


app = FastAPI(title=settings.app_name)

# Allow frontend dev server and same-origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post(f"{settings.api_prefix}/search", response_model=SearchRequestRead)
def create_search(search_in: SearchRequestCreate, db: Session = Depends(get_db)):
    search_request = SearchRequest(query=search_in.query)
    db.add(search_request)
    db.commit()
    db.refresh(search_request)
    return search_request


