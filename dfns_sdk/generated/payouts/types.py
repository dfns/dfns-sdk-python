"""Types for the payouts domain."""

from typing import Any, Literal, TypedDict

from typing_extensions import NotRequired


class ListPayoutsResponse(TypedDict, total=False):
    """listPayouts response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListPayoutsQuery(TypedDict, total=False):
    """listPayouts query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]
    walletId: NotRequired[str]
    status: NotRequired[list[Literal["Processing", "Completed", "Failed", "Rejected", "Expired", "Canceled"]]]
    provider: NotRequired[list[Literal["Borderless", "CircleMint"]]]


class RequestPayoutQuoteResponse(TypedDict, total=False):
    """requestPayoutQuote response."""

    provider: Literal["Borderless", "CircleMint"]
    asset: dict[str, Any]
    timestamp: str
    quotes: list[dict[str, Any]]


class CreatePayoutActionResponse(TypedDict, total=False):
    """createPayoutAction response."""

    pass


# Deprecated: use RequestPayoutQuoteResponse instead.
CreatePayoutQuoteResponse = RequestPayoutQuoteResponse
