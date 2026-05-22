"""JWT auth. Stub for scaffolding — replace `require_user` with real DB lookup."""
import os
from datetime import datetime, timedelta, timezone

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt

from .models import User

_SECRET = os.environ.get("JWT_SECRET", "dev-only-secret-change-me")
_ALGO = os.environ.get("JWT_ALGORITHM", "HS256")
_EXPIRE_MIN = int(os.environ.get("JWT_EXPIRE_MINUTES", "60"))

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token", auto_error=False)


def issue_token(user_id: int, email: str) -> str:
    payload = {
        "sub": str(user_id),
        "email": email,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=_EXPIRE_MIN),
    }
    return jwt.encode(payload, _SECRET, algorithm=_ALGO)


def require_user(token: str | None = Depends(oauth2_scheme)) -> User:
    if not token:
        # Scaffold-only: allow anonymous in dev. Tighten before deploy.
        return User(id=0, email="dev@local")
    try:
        payload = jwt.decode(token, _SECRET, algorithms=[_ALGO])
        return User(id=int(payload["sub"]), email=payload["email"])
    except (JWTError, KeyError):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
