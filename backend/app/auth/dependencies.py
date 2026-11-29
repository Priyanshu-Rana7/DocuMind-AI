from typing import Optional
import secrets
from fastapi import Header, HTTPException
from app.core.config import settings
from app.users.schemas import UserResponse


def validate_api_key(provided_key: Optional[str]) -> None:
    """Reject missing or invalid deployment API keys without revealing key details."""
    if not settings.API_KEY or not provided_key or not secrets.compare_digest(provided_key, settings.API_KEY):
        raise HTTPException(status_code=401, detail="A valid X-API-Key is required.")


async def get_current_user(x_api_key: Optional[str] = Header(default=None)) -> Optional[UserResponse]:
    """
    FastAPI dependency placeholder for user authentication.
    When ENABLE_AUTH is False, returns a system default user representation.
    """
    if not settings.ENABLE_AUTH:
        # Auth disabled for MVP - return default system context
        return UserResponse(
            id="sys_default_user",
            email="admin@aiinvoicereader.local",
            full_name="System Default User",
            is_active=True,
            is_superuser=True,
            created_at="2026-01-01T00:00:00Z",
        )
    
    validate_api_key(x_api_key)

    return UserResponse(
        id="api_key_user",
        email="api-key-user@documind.local",
        full_name="API Key User",
        is_active=True,
        is_superuser=True,
        created_at="2026-01-01T00:00:00Z",
    )
