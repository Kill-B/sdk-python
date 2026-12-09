from killb.api_requests import ApiRequests
from killb.types.conversions import GetChannelingOperationTypesResponse


class ChannelingOperationTypes:
    """
        A class to list the channeling operation types a conversion can use.
    """
    def __init__(self, api_requests: ApiRequests):
        self.api_requests = api_requests

    def list(self) -> GetChannelingOperationTypesResponse:
        """
            Lists the active channeling operation types.
        """
        return self.api_requests.request(method="GET", endpoint="channeling-operation-types")
