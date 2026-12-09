from typing import Optional

from killb._helpers import encode_id, idempotency_headers, with_query
from killb.api_requests import ApiRequests
from killb.types.payouts import (CreateBatchPayoutInput, CreatePayoutInput, CreatePayoutResponse, GetPayoutQuery,
                                 GetPayoutQueryResponse)


class Payouts:
    """
        A class to interact with the Payout endpoints of the KillB API.

        Methods
        -------
        create(data, idempotency_key=None) -> CreatePayoutResponse
            Creates a payout.
        list(query=None) -> GetPayoutQueryResponse
            Lists payouts.
        get_by_id(payout_id) -> CreatePayoutResponse
            Retrieves a payout by its ID.
        create_batch(data, idempotency_key=None) -> dict
            Creates a batch of payouts.
    """
    def __init__(self, api_requests: ApiRequests):
        self.api_requests = api_requests

    def create(self, data: CreatePayoutInput, idempotency_key: Optional[str] = None) -> CreatePayoutResponse:
        """
            Creates a payout from a pre-fund account to a beneficiary.

            Parameters
            ----------
            data : CreatePayoutInput
                preFundAccountId, amount and the beneficiary (BankBeneficiary, BrebBeneficiary, WalletBeneficiary,
                AchBeneficiary, WireBeneficiary or SwiftBeneficiary).
            idempotency_key : str, optional
                Sent as the Idempotency-Key header. Retrying with the same key doesn't create a second payout.

            Example
            -------
            >>> client.Payouts.create({
            ...     "preFundAccountId": "2b6f1c9e-a4d3-4e5f-b6a7-c8d9eafbfc1d",
            ...     "amount": 100,
            ...     "beneficiary": {"type": "ACH", "account": {...}},
            ... }, idempotency_key="payout-1001")
        """
        return self.api_requests.request(method="POST", endpoint="payouts", json=data,
                                         **idempotency_headers(idempotency_key))

    def list(self, query: Optional[GetPayoutQuery] = None) -> GetPayoutQueryResponse:
        """
            Lists payouts, filtered by limit, page, id, externalId or status.
        """
        return self.api_requests.request(method="GET", endpoint=with_query("payouts", query))

    def get_by_id(self, payout_id: str) -> CreatePayoutResponse:
        """
            Retrieves a payout by its ID.
        """
        return self.api_requests.request(method="GET", endpoint=f"payouts/{encode_id(payout_id)}")

    def create_batch(self, data: CreateBatchPayoutInput, idempotency_key: Optional[str] = None) -> Optional[dict]:
        """
            Creates a batch of payouts from one pre-fund account.

            Returns
            -------
            dict or None
                The API body as received, or None when it is empty.
        """
        return self.api_requests.request(method="POST", endpoint="payouts/batch", json=data,
                                         **idempotency_headers(idempotency_key))
