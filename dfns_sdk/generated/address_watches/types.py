"""Types for the address_watches domain."""

from typing import Any, Literal, TypedDict

from typing_extensions import NotRequired


class ListAddressWatchesResponse(TypedDict, total=False):
    """listAddressWatches response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListAddressWatchesQuery(TypedDict, total=False):
    """listAddressWatches query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]


class CreateAddressWatchRequest(TypedDict, total=False):
    """createAddressWatch request body."""

    network: Literal[
        "ArbitrumOne",
        "ArbitrumSepolia",
        "Arc",
        "ArcTestnet",
        "Areum",
        "AvalancheC",
        "AvalancheCFuji",
        "Base",
        "BaseSepolia",
        "Berachain",
        "BerachainBepolia",
        "Bob",
        "BobSepolia",
        "Bsc",
        "BscTestnet",
        "Celo",
        "CeloSepolia",
        "Codex",
        "CodexSepolia",
        "Ethereum",
        "EthereumClassic",
        "EthereumClassicMordor",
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
        "SeiAtlantic2",
        "SeiPacific1",
        "Solana",
        "SolanaDevnet",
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
    ]
    address: str
    name: NotRequired[str]
    externalId: NotRequired[str]


class CreateAddressWatchResponse(TypedDict, total=False):
    """createAddressWatch response."""

    id: str
    network: Literal[
        "ArbitrumOne",
        "ArbitrumSepolia",
        "Arc",
        "ArcTestnet",
        "Areum",
        "AvalancheC",
        "AvalancheCFuji",
        "Base",
        "BaseSepolia",
        "Berachain",
        "BerachainBepolia",
        "Bob",
        "BobSepolia",
        "Bsc",
        "BscTestnet",
        "Celo",
        "CeloSepolia",
        "Codex",
        "CodexSepolia",
        "Ethereum",
        "EthereumClassic",
        "EthereumClassicMordor",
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
        "SeiAtlantic2",
        "SeiPacific1",
        "Solana",
        "SolanaDevnet",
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
    ]
    address: str
    name: NotRequired[str]
    externalId: NotRequired[str]
    status: Literal["Active", "Archived"]
    dateCreated: str
    dateDeleted: NotRequired[str]


class GetAddressWatchResponse(TypedDict, total=False):
    """getAddressWatch response."""

    id: str
    network: Literal[
        "ArbitrumOne",
        "ArbitrumSepolia",
        "Arc",
        "ArcTestnet",
        "Areum",
        "AvalancheC",
        "AvalancheCFuji",
        "Base",
        "BaseSepolia",
        "Berachain",
        "BerachainBepolia",
        "Bob",
        "BobSepolia",
        "Bsc",
        "BscTestnet",
        "Celo",
        "CeloSepolia",
        "Codex",
        "CodexSepolia",
        "Ethereum",
        "EthereumClassic",
        "EthereumClassicMordor",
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
        "SeiAtlantic2",
        "SeiPacific1",
        "Solana",
        "SolanaDevnet",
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
    ]
    address: str
    name: NotRequired[str]
    externalId: NotRequired[str]
    status: Literal["Active", "Archived"]
    dateCreated: str
    dateDeleted: NotRequired[str]


class DeleteAddressWatchResponse(TypedDict, total=False):
    """deleteAddressWatch response."""

    id: str
    network: Literal[
        "ArbitrumOne",
        "ArbitrumSepolia",
        "Arc",
        "ArcTestnet",
        "Areum",
        "AvalancheC",
        "AvalancheCFuji",
        "Base",
        "BaseSepolia",
        "Berachain",
        "BerachainBepolia",
        "Bob",
        "BobSepolia",
        "Bsc",
        "BscTestnet",
        "Celo",
        "CeloSepolia",
        "Codex",
        "CodexSepolia",
        "Ethereum",
        "EthereumClassic",
        "EthereumClassicMordor",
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
        "SeiAtlantic2",
        "SeiPacific1",
        "Solana",
        "SolanaDevnet",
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
    ]
    address: str
    name: NotRequired[str]
    externalId: NotRequired[str]
    status: Literal["Active", "Archived"]
    dateCreated: str
    dateDeleted: NotRequired[str]


class GetAddressWatchAssetsResponse(TypedDict, total=False):
    """getAddressWatchAssets response."""

    addressWatchId: str
    network: Literal[
        "ArbitrumOne",
        "ArbitrumSepolia",
        "Arc",
        "ArcTestnet",
        "Areum",
        "AvalancheC",
        "AvalancheCFuji",
        "Base",
        "BaseSepolia",
        "Berachain",
        "BerachainBepolia",
        "Bob",
        "BobSepolia",
        "Bsc",
        "BscTestnet",
        "Celo",
        "CeloSepolia",
        "Codex",
        "CodexSepolia",
        "Ethereum",
        "EthereumClassic",
        "EthereumClassicMordor",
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
        "SeiAtlantic2",
        "SeiPacific1",
        "Solana",
        "SolanaDevnet",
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
    ]
    assets: list[dict[str, Any]]
    netWorth: NotRequired[dict[str, Any]]


class GetAddressWatchAssetsQuery(TypedDict, total=False):
    """getAddressWatchAssets query parameters."""

    netWorth: NotRequired[Literal["true"]]


class GetAddressWatchBlockchainEventsResponse(TypedDict, total=False):
    """getAddressWatchBlockchainEvents response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]
    addressWatchId: str
    network: Literal[
        "ArbitrumOne",
        "ArbitrumSepolia",
        "Arc",
        "ArcTestnet",
        "Areum",
        "AvalancheC",
        "AvalancheCFuji",
        "Base",
        "BaseSepolia",
        "Berachain",
        "BerachainBepolia",
        "Bob",
        "BobSepolia",
        "Bsc",
        "BscTestnet",
        "Celo",
        "CeloSepolia",
        "Codex",
        "CodexSepolia",
        "Ethereum",
        "EthereumClassic",
        "EthereumClassicMordor",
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
        "SeiAtlantic2",
        "SeiPacific1",
        "Solana",
        "SolanaDevnet",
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
    ]


class GetAddressWatchBlockchainEventsQuery(TypedDict, total=False):
    """getAddressWatchBlockchainEvents query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]
    name: NotRequired[str]
    contract: NotRequired[str]
    txHash: NotRequired[str]


class GetAddressWatchHistoryResponse(TypedDict, total=False):
    """getAddressWatchHistory response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]
    addressWatchId: str
    network: Literal[
        "ArbitrumOne",
        "ArbitrumSepolia",
        "Arc",
        "ArcTestnet",
        "Areum",
        "AvalancheC",
        "AvalancheCFuji",
        "Base",
        "BaseSepolia",
        "Berachain",
        "BerachainBepolia",
        "Bob",
        "BobSepolia",
        "Bsc",
        "BscTestnet",
        "Celo",
        "CeloSepolia",
        "Codex",
        "CodexSepolia",
        "Ethereum",
        "EthereumClassic",
        "EthereumClassicMordor",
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
        "SeiAtlantic2",
        "SeiPacific1",
        "Solana",
        "SolanaDevnet",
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
    ]


class GetAddressWatchHistoryQuery(TypedDict, total=False):
    """getAddressWatchHistory query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]
    direction: NotRequired[Literal["In", "Out"]]
    kind: NotRequired[
        Literal[
            "NativeTransfer",
            "Aip21Transfer",
            "AsaTransfer",
            "AssetTransfer",
            "Cip56Transfer",
            "Cis2Transfer",
            "Cis7Transfer",
            "CoinTransfer",
            "Erc20Transfer",
            "Erc721Transfer",
            "Erc7984Transfer",
            "HederaErc20Transfer",
            "HederaErc721Transfer",
            "Hip17Transfer",
            "HtsTransfer",
            "IouTransfer",
            "LockedCoinTransfer",
            "Sep41Transfer",
            "Snip2Transfer",
            "Snip3Transfer",
            "SplTransfer",
            "Spl2022Transfer",
            "Tep74Transfer",
            "Trc10Transfer",
            "Trc20Transfer",
            "Trc721Transfer",
            "UtxoTransfer",
            "Xls33Transfer",
        ]
    ]
    contract: NotRequired[str]
