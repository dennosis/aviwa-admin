import time
from ..core.soe.services.soe_jwt_validator import SoeJwtValidator


class SoeJwtCacheService:
    def __init__(self, issuer_url: str, client_id=None, ttl=3600):
        self.issuer_url = issuer_url
        self.client_id = client_id
        self.ttl = ttl
        self._validator = None
        self._last_refresh = 0

    def _refresh(self):
        self._validator = SoeJwtValidator(self.issuer_url, self.client_id)
        self._last_refresh = time.time()

    def get(self):
        if not self._validator or time.time() - self._last_refresh > self.ttl:
            self._refresh()
        return self._validator
