from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta

SECRET = "CAMBIA_ESTO"
pwd = CryptContext(schemes=["bcrypt"])

def hash_password(p): return pwd.hash(p)
def verify_password(p, h): return pwd.verify(p, h)

def create_token(user_id):
    return jwt.encode(
        {"sub": str(user_id), "exp": datetime.utcnow()+timedelta(days=1)},
        SECRET,
        algorithm="HS256"
    )
