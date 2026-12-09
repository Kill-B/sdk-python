from typing import Any, Dict, List, Optional, TypedDict, Union


class GetPayinQuery(TypedDict, total=False):
    limit: Optional[int]
    page: Optional[int]
    id: Optional[str]
    externalId: Optional[str]
    status: Optional[str]


class CreatePayinInput(TypedDict, total=False):
    preFundAccountId: str
    method: str
    amount: Union[int, float]
    externalId: Optional[str]
    metadata: Optional[Dict[str, Any]]


class CreatePayinResponse(TypedDict, total=False):
    id: str
    amount: Union[int, float]
    currency: str
    method: str
    paymentInfo: Optional[List[str]]
    status: str
    details: Optional[str]
    externalId: Optional[str]
    metadata: Optional[Dict[str, Any]]
    createdAt: str
    updatedAt: str


class GetPayinQueryResponse(TypedDict, total=False):
    payins: List[CreatePayinResponse]
    totalPage: Union[int, float]
