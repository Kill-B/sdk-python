from typing import List, TypedDict


class GetBanksResponse(TypedDict, total=False):
    code: str
    companyName: str
    countryCode: str
    tradeName: str
    updatedAt: str
    createdAt: str
    accountTypes: List[str]
    id: str
