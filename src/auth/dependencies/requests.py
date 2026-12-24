from fastapi import Depends, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials


SECURITY_BEARER = HTTPBearer()


def get_request_path(request: Request) -> str:
    return request.url.path


def get_access_token(
    credentials: HTTPAuthorizationCredentials = Depends(SECURITY_BEARER),
) -> str:
    return credentials.credentials
