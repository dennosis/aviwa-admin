from typing import List, Dict, Any
import requests
from ..models.soe_user_action import SoeUserAction


class SoeUserRepository:

    def __init__(
        self,
        api_url: str,
        system_acronym: str,
    ):
        self.api_uri = f"{api_url}/usuarios"
        self.system_acronym = system_acronym
        self.session = requests.Session()

    def get_actions(
        self,
        user_code: int,
        headers: Dict[str, str],
    ) -> List[SoeUserAction]:

        soe_classes_uri = (
            f"{self.api_uri}/{user_code}/acoes?siglaSistema={self.system_acronym}"
        )

        try:
            response = self.session.get(soe_classes_uri, headers=headers)
            response.raise_for_status()
            actions_data: List[Dict[str, Any]] = response.json()
        except requests.exceptions.RequestException as exep:
            raise RuntimeError(
                f"Erro ao buscar ações do SOE: {soe_classes_uri}"
            ) from exep

        soe_actions: List[SoeUserAction] = [
            SoeUserAction(**data) for data in actions_data
        ]

        return soe_actions
