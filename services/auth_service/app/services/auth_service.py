import sqlite3
from datetime import datetime, timezone
from fastapi import HTTPException
from app.db.config import get_conn
from app.core.security import hash_password, verify_password, create_access_token, create_refresh_token, hash_token, decode_access_token

def register_user(email: str, password: str) -> dict:
    try:
        with get_conn() as conn:
            conn.execute("INSERT INTO users (email, password_hash) VALUES (?, ?)", (email, hash_password(password)))
        return {"message": "User registered"}
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="Email already registered")

def login_user(email: str, password: str) -> dict:
    with get_conn() as conn:
        row = conn.execute("SELECT id, password_hash FROM users WHERE email = ?", (email,)).fetchone()
        if not row or not verify_password(password, row["password_hash"]):
            raise HTTPException(status_code=401, detail="Invalid credentials")
        raw_refresh, tok_hash, exp = create_refresh_token()
        conn.execute("INSERT INTO refresh_tokens (token_hash, user_id, expires_at) VALUES (?, ?, ?)", (tok_hash, row["id"], exp))
        return {"access_token": create_access_token(row["id"]), "refresh_token": raw_refresh, "token_type": "bearer"}

def rotate_refresh_token(raw_refresh: str) -> dict:
    tok_hash = hash_token(raw_refresh)
    with get_conn() as conn:
        row = conn.execute("SELECT user_id, expires_at, revoked FROM refresh_tokens WHERE token_hash = ?", (tok_hash,)).fetchone()
        if not row or row["revoked"] == 1 or datetime.fromisoformat(row["expires_at"]) < datetime.now(timezone.utc):
            raise HTTPException(status_code=401, detail="Invalid or expired refresh token")
        conn.execute("UPDATE refresh_tokens SET revoked = 1 WHERE token_hash = ?", (tok_hash,))
        new_raw, new_hash, new_exp = create_refresh_token()
        conn.execute("INSERT INTO refresh_tokens (token_hash, user_id, expires_at) VALUES (?, ?, ?)", (new_hash, row["user_id"], new_exp))
        return {"access_token": create_access_token(row["user_id"]), "refresh_token": new_raw, "token_type": "bearer"}

def verify_access_header(authorization: str | None) -> str:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing Authorization header")
    try:
        payload = decode_access_token(authorization.split(" ", 1)[1])
        return str(payload["sub"])
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired access token")
