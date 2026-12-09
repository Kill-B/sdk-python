from typing import List

from killb._helpers import with_query
from killb.api_requests import ApiRequests
from killb.types.banks import GetBanksResponse


class Banks:
    """
        A class to interact with the Bank endpoints of the KillB API.
    """
    def __init__(self, api_requests: ApiRequests):
        self.api_requests = api_requests

    def list(self, country_code: str) -> List[GetBanksResponse]:
        """
            Lists the banks of a country.

            Parameters
            ----------
            country_code : str
                The country code, for example "CO".

            Returns
            -------
            List[GetBanksResponse]
                The banks of that country.
        """
        return self.api_requests.request(method="GET", endpoint=with_query("banks", {"countryCode": country_code}))
