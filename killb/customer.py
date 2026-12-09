from typing import List

from killb.api_requests import ApiRequests
from killb.types.customer import (CreatePreFundAccount, CreatePreFundAccountResponse, GetBalancesResponse,
                                  GetCustomerLiquidityResponse)


class Customer:
    """
        A class to interact with the Customer endpoints of the KillB API.

        Methods
        -------
        create_pre_fund_account(data) -> CreatePreFundAccountResponse
        get_liquidities() -> List[GetCustomerLiquidityResponse]
        get_balances() -> List[GetBalancesResponse]
    """
    def __init__(self, api_requests: ApiRequests):
        self.api_requests = api_requests

    def create_pre_fund_account(self, data: CreatePreFundAccount) -> CreatePreFundAccountResponse:
        """
            Creates a pre-fund account for a currency and network.

            Example
            -------
            >>> client.Customer.create_pre_fund_account({"currency": "USDT", "network": "POLYGON"})
        """
        return self.api_requests.request(method="POST", endpoint="customers/pre-fund/create", json=data)

    def get_liquidities(self) -> List[GetCustomerLiquidityResponse]:
        """
            Retrieves the customer's liquidity per currency.
        """
        return self.api_requests.request(method="GET", endpoint="customers/liquidities")

    def get_balances(self) -> List[GetBalancesResponse]:
        """
            Retrieves the customer's balances.
        """
        return self.api_requests.request(method="GET", endpoint="customers/balances")
