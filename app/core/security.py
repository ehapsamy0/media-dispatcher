from fastapi import Header, HTTPException, status

from app.core.config import settings


async def require_api_key(x_api_key: str | None = Header(default=None, alias="X-API-Key")) -> None:
    if not x_api_key or x_api_key != settings.api_key:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid API key")


async def require_provider_token(
    x_provider_token: str | None = Header(default=None, alias="X-Provider-Token"),
) -> None:
    if not x_provider_token or x_provider_token != settings.provider_token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid provider token")
