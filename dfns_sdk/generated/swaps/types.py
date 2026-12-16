"""Types for the swaps domain."""

from typing import Any, Literal, TypedDict

from typing_extensions import NotRequired


class ListSwapsResponse(TypedDict, total=False):
    """listSwaps response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListSwapsQuery(TypedDict, total=False):
    """listSwaps query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]


class CreateSwapResponse(TypedDict, total=False):
    """createSwap response."""

    id: str
    quoteId: str
    reference: Any
    walletId: str
    targetWalletId: str
    status: Literal["PendingPolicyApproval", "InProgress", "Completed", "Failed", "Rejected"]
    provider: Literal["UniswapX", "UniswapClassic", "CircleCctp"]
    feeSponsorId: NotRequired[str]
    quotedSourceAsset: dict[str, Any]
    quotedTargetAsset: dict[str, Any]
    slippageBps: float
    dateCreated: str
    requestBody: dict[str, Any]
    requester: dict[str, Any]
    failureReason: NotRequired[str]
    protocolStatus: NotRequired[str]


class RequestSwapQuoteResponse(TypedDict, total=False):
    """requestSwapQuote response."""

    id: str
    walletId: str
    targetWalletId: NotRequired[str]
    provider: Literal["UniswapX", "UniswapClassic", "CircleCctp"]
    sourceAsset: dict[str, Any]
    targetAsset: dict[str, Any]
    slippageBps: int
    fee: NotRequired[str]
    dateCreated: str
    requestBody: dict[str, Any]
    requester: dict[str, Any]


class GetSwapResponse(TypedDict, total=False):
    """getSwap response."""

    id: str
    quoteId: str
    reference: Any
    walletId: str
    targetWalletId: str
    status: Literal["PendingPolicyApproval", "InProgress", "Completed", "Failed", "Rejected"]
    provider: Literal["UniswapX", "UniswapClassic", "CircleCctp"]
    feeSponsorId: NotRequired[str]
    quotedSourceAsset: dict[str, Any]
    quotedTargetAsset: dict[str, Any]
    slippageBps: float
    dateCreated: str
    requestBody: dict[str, Any]
    requester: dict[str, Any]
    failureReason: NotRequired[str]
    protocolStatus: NotRequired[str]


class GetSwapQuoteResponse(TypedDict, total=False):
    """getSwapQuote response."""

    id: str
    walletId: str
    targetWalletId: NotRequired[str]
    provider: Literal["UniswapX", "UniswapClassic", "CircleCctp"]
    sourceAsset: dict[str, Any]
    targetAsset: dict[str, Any]
    slippageBps: int
    fee: NotRequired[str]
    dateCreated: str
    requestBody: dict[str, Any]
    requester: dict[str, Any]


# Deprecated: use RequestSwapQuoteResponse instead.
CreateSwapQuoteResponse = RequestSwapQuoteResponse
