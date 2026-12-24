from typing import List, Optional
import requests
from ..models.soe_organization import SoeOrganization
from ..repositories.soe_organizations_repository import SoeOrganizationRepository


class SoeOrganizationService:

    AUTHORIZATION_LABEL: str = "Authorization"
    BEARER_LABEL: str = "Bearer"

    def __init__(self, repo: SoeOrganizationRepository):
        self.repo = repo

    def get_organization(
        self,
        organization_code: int,
        access_token: str,
    ) -> Optional[SoeOrganization]:
        headers = {self.AUTHORIZATION_LABEL: f"{self.BEARER_LABEL} {access_token}"}
        try:
            return self.repo.get_organization(organization_code, headers)
        except requests.RequestException:
            return None

    def get_all_organizations(
        self,
        access_token: str,
    ) -> List[SoeOrganization]:
        headers = {self.AUTHORIZATION_LABEL: f"{self.BEARER_LABEL} {access_token}"}
        return self.repo.get_all_organizations(headers)
