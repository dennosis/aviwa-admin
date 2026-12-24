from typing import Optional, Dict, Any
import base64
import json
import requests
from authlib.jose import JsonWebToken, JsonWebKey


class SoeJwtValidator:

    def __init__(self, issuer_url: str, client_id: Optional[str] = None):
        self.issuer_url = issuer_url.rstrip("/")
        self.client_id = client_id

        oidc_config = self._fetch_oidc_config()
        self.jwks_uri = oidc_config["jwks_uri"]
        self.algorithms = oidc_config.get(
            "id_token_signing_alg_values_supported", ["RS256"]
        )
        self.jwks = self._fetch_jwks()
        self.jwt = JsonWebToken(self.algorithms)

    def _fetch_oidc_config(self) -> Dict[str, Any]:
        url = f"{self.issuer_url}/.well-known/openid-configuration"
        resp = requests.get(url, timeout=5)
        resp.raise_for_status()
        return resp.json()

    def _fetch_jwks(self) -> Dict[str, Any]:
        resp = requests.get(self.jwks_uri, timeout=5)
        resp.raise_for_status()
        return JsonWebKey.import_key_set(resp.json())

    def _decode_header_segment(self, token: str) -> Dict[str, Any]:
        """Decodifica apenas o header do JWT (sem validação)."""
        try:
            header_segment = token.split(".")[0]
            padded = header_segment + "=" * (-len(header_segment) % 4)
            header_bytes = base64.urlsafe_b64decode(padded)
            return json.loads(header_bytes.decode("utf-8"))
        except Exception as ex:
            raise ValueError(f"Erro ao decodificar header do token: {token}") from ex

    def _infer_token_type(self, claims: Dict[str, Any]) -> str:
        """Tenta identificar o tipo do token com base nos campos."""
        if "nonce" in claims:
            return "id_token"
        if "scp" in claims or "scope" in claims:
            return "access_token"
        return "unknown"

    def decode(self, token_bruto: str) -> Optional[Dict[str, Any]]:
        # Decodifica manualmente o header
        header = self._decode_header_segment(token_bruto)
        alg = header.get("alg")
        if alg not in self.algorithms:
            raise ValueError(f"Algoritmo {alg} não suportado ({self.algorithms})")

        # Decodifica e valida o token
        claims = self.jwt.decode(token_bruto, self.jwks)
        claims.validate()

        iss = claims.get("iss")
        if iss != self.issuer_url:
            raise ValueError(f"Issuer inválido: {iss} (esperado {self.issuer_url})")

        token_type = self._infer_token_type(claims)

        if self.client_id and token_type == "id_token":
            aud = claims.get("aud")
            aud_list = aud if isinstance(aud, list) else [aud]
            if self.client_id not in aud_list:
                raise ValueError(f"Audience inválido: {aud_list}")

        elif token_type == "access_token":
            pass

        return claims
