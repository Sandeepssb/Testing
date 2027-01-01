import os, hashlib, secrets
from datetime import datetime, timedelta, timezone
import jwt
from pwdlib import PasswordHash

SECRET_KEY = os.getenv("JWT_SECRET_KEY", "change-this-in-production")
ALGO = "HS256"
pwd_hash = PasswordHash.recommended()

def hash_password(password: str) -> str:
    return pwd_hash.hash(password)

def verify_password(password: str, hashed: str) -> bool:
    return pwd_hash.verify(password, hashed)

def create_access_token(user_id: int) -> str:
    exp = datetime.now(timezone.utc) + timedelta(minutes=15)
    return jwt.encode({"sub": str(user_id), "exp": exp}, SECRET_KEY, algorithm=ALGO)

def decode_access_token(token: str) -> dict:
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGO])

def create_refresh_token() -> tuple[str, str, str]:
    raw = secrets.token_urlsafe(32)
    tok_hash = hashlib.sha256(raw.encode()).hexdigest()
    exp = (datetime.now(timezone.utc) + timedelta(days=7)).isoformat()
    return raw, tok_hash, exp

def hash_token(raw: str) -> str:
    return hashlib.sha256(raw.encode()).hexdigest()
