from typing import List, Dict, Any, Optional
import requests
from ..models.soe_organization import SoeOrganization


class SoeOrganizationRepository:

    def __init__(self, api_url: str):
        self.api_uri = f"{api_url}/organizacoes"
        self.session = requests.Session()

    def get_organization(
        self,
        organization_code: int,
        headers: Dict[str, str],
    ) -> Optional[SoeOrganization]:
        response = self.session.get(
            f"{self.api_uri}/{organization_code}", headers=headers
        )
        response.raise_for_status()
        data: Dict[str, Any] = response.json()
        return SoeOrganization(cod=organization_code, **data)

    def get_all_organizations(
        self,
        headers: Dict[str, str],
    ) -> List[SoeOrganization]:
        response = self.session.get(self.api_uri, headers=headers)
        organizations_data: List[Dict[str, Any]] = response.json()

        return [SoeOrganization(**data) for data in organizations_data]
