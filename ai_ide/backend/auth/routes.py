from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from auth.models import User
from auth.security import hash_password, verify_password, create_token

router = APIRouter(prefix="/auth")
User.metadata.create_all(bind=engine)

def db():
    d = SessionLocal()
    try: yield d
    finally: d.close()

@router.post("/register")
def register(email: str, password: str, db: Session = Depends(db)):
    if db.query(User).filter_by(email=email).first():
        raise HTTPException(400, "Existe")
    db.add(User(email=email, password=hash_password(password)))
    db.commit()
    return {"ok": True}

@router.post("/login")
def login(email: str, password: str, db: Session = Depends(db)):
    u = db.query(User).filter_by(email=email).first()
    if not u or not verify_password(password, u.password):
        raise HTTPException(401, "Credenciales inválidas")
    return {"token": create_token(u.id)}
