"""Types for the allocations domain."""

from typing import Any, Literal, TypedDict

from typing_extensions import NotRequired


class CreateAllocationQuoteRequest(TypedDict, total=False):
    """createAllocationQuote request body."""

    walletId: str
    protocol: Literal["0fns"]
    kind: Literal["Deposit", "Withdraw"]
    sourceAsset: dict[str, Any]
    targetAsset: dict[str, Any]


class CreateAllocationQuoteResponse(TypedDict, total=False):
    """createAllocationQuote response."""

    walletId: str
    protocol: Literal[
        "0fns",
        "SkySusds",
        "GauntletUsdcPrime",
        "SteakhouseUsdt",
        "GauntletUsdcPrimeBase",
        "SteakhouseUsdcBase",
        "SentoraPyusdMain",
    ]
    kind: Literal["Deposit", "Withdraw"]
    sourceAsset: dict[str, Any]
    targetAsset: dict[str, Any]
    estFillTime: int
    dateCreated: str


class ListAllocationsResponse(TypedDict, total=False):
    """listAllocations response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListAllocationsQuery(TypedDict, total=False):
    """listAllocations query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]


class CreateAllocationResponse(TypedDict, total=False):
    """createAllocation response."""

    id: str
    walletId: str
    protocol: Literal[
        "0fns",
        "SkySusds",
        "GauntletUsdcPrime",
        "SteakhouseUsdt",
        "GauntletUsdcPrimeBase",
        "SteakhouseUsdcBase",
        "SentoraPyusdMain",
    ]
    provider: NotRequired[Literal["M0", "Yield.xyz"]]
    amount: dict[str, Any]
    rewards: dict[str, Any]
    dateCreated: str
    actions: list[dict[str, Any]]


class ListAllocationActionsResponse(TypedDict, total=False):
    """listAllocationActions response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListAllocationActionsQuery(TypedDict, total=False):
    """listAllocationActions query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]


class CreateAllocationActionResponse(TypedDict, total=False):
    """createAllocationAction response."""

    id: str
    walletId: str
    protocol: Literal[
        "0fns",
        "SkySusds",
        "GauntletUsdcPrime",
        "SteakhouseUsdt",
        "GauntletUsdcPrimeBase",
        "SteakhouseUsdcBase",
        "SentoraPyusdMain",
    ]
    provider: NotRequired[Literal["M0", "Yield.xyz"]]
    amount: dict[str, Any]
    rewards: dict[str, Any]
    dateCreated: str
    actions: list[dict[str, Any]]


class GetAllocationResponse(TypedDict, total=False):
    """getAllocation response."""

    id: str
    walletId: str
    protocol: Literal[
        "0fns",
        "SkySusds",
        "GauntletUsdcPrime",
        "SteakhouseUsdt",
        "GauntletUsdcPrimeBase",
        "SteakhouseUsdcBase",
        "SentoraPyusdMain",
    ]
    provider: NotRequired[Literal["M0", "Yield.xyz"]]
    amount: dict[str, Any]
    rewards: dict[str, Any]
    dateCreated: str
    actions: list[dict[str, Any]]


# getAllocationsInfo response.
GetAllocationsInfoResponse = TypedDict(
    "GetAllocationsInfoResponse",
    {
        "0fns": NotRequired[dict[str, Any]],
        "SkySusds": NotRequired[dict[str, Any]],
        "GauntletUsdcPrime": NotRequired[dict[str, Any]],
        "SteakhouseUsdt": NotRequired[dict[str, Any]],
        "GauntletUsdcPrimeBase": NotRequired[dict[str, Any]],
        "SteakhouseUsdcBase": NotRequired[dict[str, Any]],
        "SentoraPyusdMain": NotRequired[dict[str, Any]],
    },
    total=False,
)


class Cancel0fnsOrderPlacementRequest(TypedDict, total=False):
    """cancel0fnsOrderPlacement request body."""

    allocationActionId: str
    externalId: NotRequired[str]
    feeSponsorId: NotRequired[str]


class Cancel0fnsOrderPlacementResponse(TypedDict, total=False):
    """cancel0fnsOrderPlacement response."""

    transactionId: str
