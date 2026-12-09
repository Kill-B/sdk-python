from typing import List, Optional, TypedDict


class CreateWebhook(TypedDict, total=False):
    url: str
    secret: str
    events: List[str]


class CreateWebhookResponse(TypedDict, total=False):
    id: str
    customerId: str
    url: str
    events: List[str]
    active: bool
    createdAt: str
    updatedAt: str


class GetWebhookResponse(TypedDict, total=False):
    id: str
    customerId: str
    url: str
    events: List[str]
    active: bool
    createdAt: str
    updatedAt: str


class UpdateWebhook(TypedDict, total=False):
    url: Optional[str]
    active: bool
    secret: str
    events: List[str]


class UpdateWebhookResponse(TypedDict, total=False):
    id: str
    customerId: str
    url: str
    events: List[str]
    active: bool
    createdAt: str
    updatedAt: str
