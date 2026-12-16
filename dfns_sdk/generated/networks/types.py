"""Types for the networks domain."""

from typing import Any, Literal, TypedDict

from typing_extensions import NotRequired


class EstimateFeesQuery(TypedDict, total=False):
    """estimateFees query parameters."""

    network: Literal[
        "Bitcoin",
        "BitcoinSignet",
        "BitcoinTestnet4",
        "Litecoin",
        "LitecoinTestnet",
        "Dogecoin",
        "DogecoinTestnet",
        "ArbitrumOne",
        "ArbitrumSepolia",
        "Arc",
        "ArcTestnet",
        "Areum",
        "AvalancheC",
        "AvalancheCFuji",
        "Base",
        "BaseSepolia",
        "Bob",
        "BobSepolia",
        "Bsc",
        "BscTestnet",
        "Berachain",
        "BerachainBepolia",
        "Celo",
        "CeloSepolia",
        "Codex",
        "CodexSepolia",
        "Ethereum",
        "EthereumSepolia",
        "EthereumHoodi",
        "FlareC",
        "FlareCCoston2",
        "FlowEvm",
        "FlowEvmTestnet",
        "HyperEvm",
        "HyperEvmTestnet",
        "Ink",
        "InkSepolia",
        "Monad",
        "MonadTestnet",
        "Optimism",
        "OptimismSepolia",
        "Plasma",
        "PlasmaTestnet",
        "Plume",
        "PlumeSepolia",
        "Polygon",
        "PolygonAmoy",
        "Rayls",
        "RaylsTestnet",
        "Robinhood",
        "RobinhoodSepolia",
        "SeiPacific1",
        "SeiAtlantic2",
        "Sonic",
        "SonicTestnet",
        "Tempo",
        "TempoModerato",
        "Tsc",
        "TscTestnet1",
        "Xdc",
        "XdcApothem",
        "XLayer",
        "XLayerSepolia",
        "Solana",
        "SolanaDevnet",
    ]


class CallFunctionRequest(TypedDict, total=False):
    """callFunction request body."""

    contract: str
    abi: dict[str, Any]
    calldata: NotRequired[dict[str, Any]]


class GetCantonValidatorResponse(TypedDict, total=False):
    """getCantonValidator response."""

    id: str
    orgId: str
    network: Literal["Canton", "CantonDevnet", "CantonTestnet"]
    name: NotRequired[str]
    kind: Literal["Shared", "Custom"]
    dateCreated: str
    partyHint: str


class UpdateCantonValidatorRequest(TypedDict, total=False):
    """updateCantonValidator request body."""

    name: NotRequired[str]
    validator: NotRequired[dict[str, Any]]
    ledger: NotRequired[dict[str, Any]]


class UpdateCantonValidatorResponse(TypedDict, total=False):
    """updateCantonValidator response."""

    id: str
    orgId: str
    network: Literal["Canton", "CantonDevnet", "CantonTestnet"]
    name: NotRequired[str]
    kind: Literal["Shared", "Custom"]
    dateCreated: str
    partyHint: str


class DeleteCantonValidatorResponse(TypedDict, total=False):
    """deleteCantonValidator response."""

    id: str
    orgId: str
    network: Literal["Canton", "CantonDevnet", "CantonTestnet"]
    name: NotRequired[str]
    kind: Literal["Shared", "Custom"]
    dateCreated: str
    partyHint: str


class ListCantonValidatorsResponse(TypedDict, total=False):
    """listCantonValidators response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListCantonValidatorsQuery(TypedDict, total=False):
    """listCantonValidators query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]


class CreateCantonValidatorResponse(TypedDict, total=False):
    """createCantonValidator response."""

    id: str
    orgId: str
    network: Literal["Canton", "CantonDevnet", "CantonTestnet"]
    name: NotRequired[str]
    kind: Literal["Shared", "Custom"]
    dateCreated: str
    partyHint: str


class ReindexTransactionRequest(TypedDict, total=False):
    """reindexTransaction request body."""

    txHash: str


class ReindexTransactionResponse(TypedDict, total=False):
    """reindexTransaction response."""

    success: Literal[True]


# Deprecated: use EstimateFeesQuery instead.
GetFeesQuery = EstimateFeesQuery
