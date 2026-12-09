from typing import Any, Dict, List, Optional, TypedDict, Union


class GetConversionQuery(TypedDict, total=False):
    limit: Optional[int]
    page: Optional[int]
    id: Optional[str]
    externalId: Optional[str]
    status: Optional[str]
    statusGroup: Optional[str]
    fromDate: Optional[str]
    toDate: Optional[str]
    channelingOperationType: Optional[str]


class CreateConversionInput(TypedDict, total=False):
    sourceAccountId: str
    destinationAccountId: str
    quotationId: str
    externalId: Optional[str]
    metadata: Optional[Dict[str, Any]]


class ConversionPricing(TypedDict, total=False):
    rateBasis: str
    marketRate: Optional[Union[int, float]]
    effectiveRate: Optional[Union[int, float]]
    feePercentage: Optional[Union[int, float]]
    feeAmount: Optional[Union[int, float]]
    feeCurrency: str


class ConversionDocumentResponse(TypedDict, total=False):
    documentType: str
    filePath: str
    uploadedAt: str


class CreateConversionResponse(TypedDict, total=False):
    id: str
    fromCurrency: str
    toCurrency: str
    fromAmount: Union[int, float]
    toAmount: Union[int, float]
    sourceAccountId: str
    destinationAccountId: str
    quotationId: str
    status: str
    marketRate: Union[int, float]
    effectiveRate: Union[int, float]
    feePercentage: Union[int, float]
    fxRate: Union[int, float]
    feeAmount: Union[int, float]
    pricing: Optional[ConversionPricing]
    fromNetwork: Optional[str]
    toNetwork: Optional[str]
    cashInMethod: Optional[str]
    cashOutMethod: Optional[str]
    details: Optional[str]
    externalId: Optional[str]
    metadata: Optional[Dict[str, Any]]
    channelingOperationType: Optional[str]
    documentationStatus: Optional[str]
    documentationRequirements: Optional[List[str]]
    documents: Optional[List[ConversionDocumentResponse]]
    createdAt: str
    updatedAt: str


class GetConversionQueryResponse(TypedDict, total=False):
    conversions: List[CreateConversionResponse]
    totalPage: Union[int, float]
    statusCounts: Dict[str, Any]


class ChannelingDocumentRequirement(TypedDict, total=False):
    documentType: str
    required: bool


class ChannelingOperationType(TypedDict, total=False):
    code: str
    labelEs: str
    sortOrder: Union[int, float]
    documentRequirements: List[ChannelingDocumentRequirement]


class GetChannelingOperationTypesResponse(TypedDict, total=False):
    operationTypes: List[ChannelingOperationType]
