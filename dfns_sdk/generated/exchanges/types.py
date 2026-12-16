"""Types for the exchanges domain."""

from typing import Any, Literal, TypedDict

from typing_extensions import NotRequired


class GetExchangeResponse(TypedDict, total=False):
    """getExchange response."""

    id: str
    name: NotRequired[str]
    kind: Literal["Binance", "Kraken", "CoinbaseApp", "CoinbasePrime", "Okx", "OkxEea", "OkxUs"]
    dateCreated: str


class DeleteExchangeResponse(TypedDict, total=False):
    """deleteExchange response."""

    deleted: Literal[True]


class ListExchangesResponse(TypedDict, total=False):
    """listExchanges response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListExchangesQuery(TypedDict, total=False):
    """listExchanges query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]


class CreateExchangeRequest(TypedDict, total=False):
    """createExchange request body."""

    name: NotRequired[str]
    kind: Literal["Binance", "Kraken", "CoinbaseApp", "CoinbasePrime", "Okx", "OkxEea", "OkxUs"]
    readConfiguration: dict[str, Any]
    writeConfiguration: dict[str, Any]


class CreateExchangeResponse(TypedDict, total=False):
    """createExchange response."""

    id: str
    name: NotRequired[str]
    kind: Literal["Binance", "Kraken", "CoinbaseApp", "CoinbasePrime", "Okx", "OkxEea", "OkxUs"]
    dateCreated: str


class ListAccountsResponse(TypedDict, total=False):
    """listAccounts response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListAccountsQuery(TypedDict, total=False):
    """listAccounts query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]


class ListAccountAssetsResponse(TypedDict, total=False):
    """listAccountAssets response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListAccountAssetsQuery(TypedDict, total=False):
    """listAccountAssets query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]


class CreateDepositResponse(TypedDict, total=False):
    """createDeposit response."""

    id: str
    exchangeId: str
    accountId: str
    transferId: NotRequired[str]
    exchangeReference: NotRequired[str]
    kind: Literal["Withdrawal", "Deposit"]
    walletId: str
    requester: dict[str, Any]
    requestBody: dict[str, Any]
    dateCreated: str


class CreateWithdrawalResponse(TypedDict, total=False):
    """createWithdrawal response."""

    id: str
    exchangeId: str
    accountId: str
    transferId: NotRequired[str]
    exchangeReference: NotRequired[str]
    kind: Literal["Withdrawal", "Deposit"]
    walletId: str
    requester: dict[str, Any]
    requestBody: dict[str, Any]
    dateCreated: str


# Deprecated: use CreateDepositResponse instead.
CreateExchangeDepositResponse = CreateDepositResponse

# Deprecated: use CreateWithdrawalResponse instead.
CreateExchangeWithdrawalResponse = CreateWithdrawalResponse
