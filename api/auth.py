"""Supabase Auth: the frontend sends the user's access token; we verify it with the project's
JWT secret (SUPABASE_JWT_SECRET) and use the user's organisation (app_metadata.org_id, else
the user id) to scope every query. Without the secret the API runs in local dev mode as org "dev"."""
from __future__ import annotations

import os
from dataclasses import dataclass

import jwt
from fastapi import Header, HTTPException


@dataclass
class User:
    id: str
    org_id: str
    email: str | None = None


def current_user(authorization: str | None = Header(default=None)) -> User:
    secret = os.environ.get("SUPABASE_JWT_SECRET")
    if not secret:
        return User(id="dev", org_id="dev")
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(401, "missing bearer token")
    try:
        claims = jwt.decode(authorization.split(" ", 1)[1], secret, algorithms=["HS256"], audience="authenticated")
    except jwt.PyJWTError as e:
        raise HTTPException(401, f"invalid token: {e}") from e
    org = (claims.get("app_metadata") or {}).get("org_id") or claims["sub"]
    return User(id=claims["sub"], org_id=org, email=claims.get("email"))
