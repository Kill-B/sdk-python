from typing import Optional, TypedDict, Union


class CreatePreFundAccount(TypedDict, total=False):
    currency: str
    network: str


class CreatePreFundAccountResponse(TypedDict, total=False):
    id: str
    type: str
    address: str
    currency: str
    network: str
    active: bool
    createdAt: str
    updatedAt: str


class GetCustomerLiquidityResponse(TypedDict, total=False):
    currency: str
    amount: Union[int, float]


class GetBalancesResponse(TypedDict, total=False):
    id: str
    customerId: str
    accountId: str
    network: str
    currency: str
    amount: Union[int, float]
    address: Optional[str]
    active: bool
    createdAt: str
    updatedAt: str
