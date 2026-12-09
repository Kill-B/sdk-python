from typing import Optional

from killb._helpers import encode_id, idempotency_headers, with_query
from killb.api_requests import ApiRequests
from killb.types.payins import CreatePayinInput, CreatePayinResponse, GetPayinQuery, GetPayinQueryResponse


class Payins:
    """
        A class to interact with the Payin endpoints of the KillB API.

        Methods
        -------
        create(data, idempotency_key=None) -> CreatePayinResponse
        list(query=None) -> GetPayinQueryResponse
        get_by_id(payin_id) -> CreatePayinResponse
    """
    def __init__(self, api_requests: ApiRequests):
        self.api_requests = api_requests

    def create(self, data: CreatePayinInput, idempotency_key: Optional[str] = None) -> CreatePayinResponse:
        """
            Creates a payin.

            Parameters
            ----------
            data : CreatePayinInput
                The payin to create.
            idempotency_key : str, optional
                Sent as the Idempotency-Key header. Retrying with the same key doesn't create a second payin.
        """
        return self.api_requests.request(method="POST", endpoint="payins", json=data,
                                         **idempotency_headers(idempotency_key))

    def list(self, query: Optional[GetPayinQuery] = None) -> GetPayinQueryResponse:
        """
            Lists payins, filtered by limit, page, id, externalId or status.
        """
        return self.api_requests.request(method="GET", endpoint=with_query("payins", query))

    def get_by_id(self, payin_id: str) -> CreatePayinResponse:
        """
            Retrieves a payin by its ID.
        """
        return self.api_requests.request(method="GET", endpoint=f"payins/{encode_id(payin_id)}")
