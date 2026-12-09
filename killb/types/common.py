from typing import TypedDict


class LogoutResponse(TypedDict, total=False):
    success: bool
    message: str


class FakerCashIn(TypedDict, total=False):
    rampId: str


class FakerCashOut(TypedDict, total=False):
    rampId: str
