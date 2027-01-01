from fastapi import APIRouter, Header, Response
from app.models.schemas import AuthRequest, RefreshRequest, TokenResponse
from app.services.auth_service import register_user, login_user, rotate_refresh_token, verify_access_header

router = APIRouter()

@router.post("/register")
def register(req: AuthRequest): return register_user(req.email, req.password)

@router.post("/login", response_model=TokenResponse)
def login(req: AuthRequest): return login_user(req.email, req.password)

@router.post("/refresh", response_model=TokenResponse)
def refresh(req: RefreshRequest): return rotate_refresh_token(req.refresh_token)

@router.get("/verify")
def verify(authorization: str | None = Header(default=None)):
    return Response(status_code=200, headers={"X-User-Id": verify_access_header(authorization)})
