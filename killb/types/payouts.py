from typing import Any, Dict, List, Literal, Optional, TypedDict, Union
from killb.types.account import AchAccountData, BrebAccountData, PSEAccount, SwiftAccountData, WalletAccount, WireAccountData


class GetPayoutQuery(TypedDict, total=False):
    limit: Optional[int]
    page: Optional[int]
    id: Optional[str]
    externalId: Optional[str]
    status: Optional[str]


class BankBeneficiary(TypedDict, total=False):
    type: Literal["BANK"]
    account: PSEAccount


class BrebBeneficiary(TypedDict, total=False):
    type: Literal["BREB"]
    account: BrebAccountData


class WalletBeneficiary(TypedDict, total=False):
    type: Literal["WALLET"]
    account: WalletAccount


class AchBeneficiary(TypedDict, total=False):
    type: Literal["ACH"]
    account: AchAccountData


class WireBeneficiary(TypedDict, total=False):
    type: Literal["WIRE"]
    account: WireAccountData


class SwiftBeneficiary(TypedDict, total=False):
    type: Literal["SWIFT"]
    account: SwiftAccountData


Beneficiary = Union[BankBeneficiary, BrebBeneficiary, WalletBeneficiary, AchBeneficiary, WireBeneficiary, SwiftBeneficiary]


class CreatePayoutInput(TypedDict, total=False):
    preFundAccountId: str
    amount: Union[int, float]
    beneficiary: Beneficiary
    externalId: Optional[str]
    metadata: Optional[Dict[str, Any]]


class CreatePayoutResponse(TypedDict, total=False):
    id: str
    amount: Union[int, float]
    currency: str
    beneficiary: Beneficiary
    status: str
    details: Optional[str]
    errorCode: Optional[str]
    errorAction: Optional[str]
    transferProof: Optional[str]
    externalId: Optional[str]
    metadata: Optional[Dict[str, Any]]
    createdAt: str
    updatedAt: str


class GetPayoutQueryResponse(TypedDict, total=False):
    payouts: List[CreatePayoutResponse]
    totalPage: Union[int, float]


class BatchPayoutItem(TypedDict, total=False):
    amount: Union[int, float]
    beneficiary: Beneficiary
    externalId: Optional[str]


class CreateBatchPayoutInput(TypedDict, total=False):
    preFundAccountId: str
    items: List[BatchPayoutItem]
    metadata: Optional[Dict[str, Any]]
