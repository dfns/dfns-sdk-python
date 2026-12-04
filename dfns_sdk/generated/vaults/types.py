"""Types for the vaults domain."""

from typing import Any, Literal, TypedDict

from typing_extensions import NotRequired


class ListVaultsResponse(TypedDict, total=False):
    """listVaults response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListVaultsQuery(TypedDict, total=False):
    """listVaults query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]


class CreateVaultRequest(TypedDict, total=False):
    """createVault request body."""

    name: NotRequired[str]
    tags: NotRequired[list[str]]
    externalId: NotRequired[str]


class CreateVaultResponse(TypedDict, total=False):
    """createVault response."""

    id: str
    orgId: str
    name: NotRequired[str]
    tags: list[str]
    externalId: NotRequired[str]
    dateCreated: str
    dateUpdated: str
    addresses: NotRequired[list[dict[str, Any]]]


class CreateVaultAddressRequest(TypedDict, total=False):
    """createVaultAddress request body."""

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
        "Bitcoin",
        "BitcoinSignet",
        "BitcoinTestnet4",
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


class CreateVaultAddressResponse(TypedDict, total=False):
    """createVaultAddress response."""

    walletId: str
    network: str
    address: str


class ListVaultLocksResponse(TypedDict, total=False):
    """listVaultLocks response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListVaultLocksQuery(TypedDict, total=False):
    """listVaultLocks query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]
    network: NotRequired[str]
    tid: NotRequired[str]


class CreateVaultLockRequest(TypedDict, total=False):
    """createVaultLock request body."""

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
    ]
    tid: str
    amount: str
    externalId: NotRequired[str]
    reason: NotRequired[str]
    beneficiary: NotRequired[str]


class CreateVaultLockResponse(TypedDict, total=False):
    """createVaultLock response."""

    id: str
    vaultId: str
    network: str
    tid: str
    amount: str
    owner: str
    externalId: NotRequired[str]
    reason: NotRequired[str]
    beneficiary: NotRequired[str]
    transferId: NotRequired[str]
    transferAmount: NotRequired[str]
    replacesLockId: NotRequired[str]
    replacedByLockId: NotRequired[str]
    dateCreated: str
    dateDeleted: NotRequired[str]


class CreateVaultTransferRequest(TypedDict, total=False):
    """createVaultTransfer request body."""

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
        "Bitcoin",
        "BitcoinSignet",
        "BitcoinTestnet4",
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
    tid: str
    to: str
    amount: str
    externalId: NotRequired[str]


class CreateVaultTransferResponse(TypedDict, total=False):
    """createVaultTransfer response."""

    id: str
    walletId: str
    network: Literal[
        "Algorand",
        "AlgorandTestnet",
        "Aptos",
        "AptosTestnet",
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
        "Bitcoin",
        "BitcoinSignet",
        "BitcoinTestnet4",
        "BitcoinCash",
        "Bob",
        "BobSepolia",
        "Bsc",
        "BscTestnet",
        "Canton",
        "CantonTestnet",
        "Cardano",
        "CardanoPreprod",
        "Concordium",
        "ConcordiumTestnet",
        "Celo",
        "CeloSepolia",
        "Codex",
        "CodexSepolia",
        "CosmosHub4",
        "CosmosIcsTestnet",
        "Dogecoin",
        "DogecoinTestnet",
        "Ethereum",
        "EthereumClassic",
        "EthereumClassicMordor",
        "EthereumSepolia",
        "EthereumHoodi",
        "FlareC",
        "FlareCCoston2",
        "FlowEvm",
        "FlowEvmTestnet",
        "Hedera",
        "HederaTestnet",
        "HyperEvm",
        "HyperEvmTestnet",
        "Ink",
        "InkSepolia",
        "InternetComputer",
        "Ion",
        "IonTestnet",
        "Iota",
        "IotaTestnet",
        "Kusama",
        "KusamaAssetHub",
        "Litecoin",
        "LitecoinTestnet",
        "Monad",
        "MonadTestnet",
        "Movement",
        "MovementTestnet",
        "Near",
        "NearTestnet",
        "Optimism",
        "OptimismSepolia",
        "Origyn",
        "Plasma",
        "PlasmaTestnet",
        "Plume",
        "PlumeSepolia",
        "Paseo",
        "PaseoAssetHub",
        "Polkadot",
        "PolkadotAssetHub",
        "Polygon",
        "PolygonAmoy",
        "Polymesh",
        "PolymeshTestnet",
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
        "Starknet",
        "StarknetSepolia",
        "Stellar",
        "StellarTestnet",
        "Sui",
        "SuiTestnet",
        "Tezos",
        "TezosShadownet",
        "Tempo",
        "TempoModerato",
        "Tsc",
        "TscTestnet1",
        "Ton",
        "TonTestnet",
        "Tron",
        "TronNile",
        "Westend",
        "WestendAssetHub",
        "Xdc",
        "XdcApothem",
        "XLayer",
        "XLayerSepolia",
        "XrpLedger",
        "XrpLedgerTestnet",
    ]
    requester: dict[str, Any]
    requestBody: dict[str, Any]
    metadata: dict[str, Any]
    status: Literal["Pending", "Executing", "Broadcasted", "Confirmed", "Failed", "Rejected"]
    reason: NotRequired[str]
    debugTrace: NotRequired[dict[str, Any]]
    txHash: NotRequired[str]
    fee: NotRequired[str]
    dateRequested: str
    datePolicyResolved: NotRequired[str]
    dateBroadcasted: NotRequired[str]
    dateConfirmed: NotRequired[str]
    approvalId: NotRequired[str]
    externalId: NotRequired[str]
    feeSponsorId: NotRequired[str]
    replacementId: NotRequired[str]
    details: NotRequired[dict[str, Any]]


class GetVaultResponse(TypedDict, total=False):
    """getVault response."""

    id: str
    orgId: str
    name: NotRequired[str]
    tags: list[str]
    externalId: NotRequired[str]
    dateCreated: str
    dateUpdated: str
    addresses: NotRequired[list[dict[str, Any]]]


class UpdateVaultRequest(TypedDict, total=False):
    """updateVault request body."""

    name: NotRequired[str]
    externalId: NotRequired[str]


class UpdateVaultResponse(TypedDict, total=False):
    """updateVault response."""

    id: str
    orgId: str
    name: NotRequired[str]
    tags: list[str]
    externalId: NotRequired[str]
    dateCreated: str
    dateUpdated: str
    addresses: NotRequired[list[dict[str, Any]]]


class GetVaultLockResponse(TypedDict, total=False):
    """getVaultLock response."""

    id: str
    vaultId: str
    network: str
    tid: str
    amount: str
    owner: str
    externalId: NotRequired[str]
    reason: NotRequired[str]
    beneficiary: NotRequired[str]
    transferId: NotRequired[str]
    transferAmount: NotRequired[str]
    replacesLockId: NotRequired[str]
    replacedByLockId: NotRequired[str]
    dateCreated: str
    dateDeleted: NotRequired[str]


class GetVaultQuarantineResponse(TypedDict, total=False):
    """getVaultQuarantine response."""

    id: str
    vaultId: str
    network: str
    transactionHash: str
    kytResult: NotRequired[dict[str, Any]]
    dateReleased: NotRequired[str]
    dateCreated: str


class ListVaultAssetsResponse(TypedDict, total=False):
    """listVaultAssets response."""

    items: list[dict[str, Any]]
    netWorth: dict[str, Any]


class ListVaultAssetsQuery(TypedDict, total=False):
    """listVaultAssets query parameters."""

    showUnverified: NotRequired[Any]
    network: NotRequired[str]


class ListVaultBalancesResponse(TypedDict, total=False):
    """listVaultBalances response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListVaultBalancesQuery(TypedDict, total=False):
    """listVaultBalances query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]
    kind: NotRequired[Literal["Available", "Outgoing", "Fee", "Incoming", "Locked", "Quarantined"]]
    network: NotRequired[str]
    tid: NotRequired[str]


class ListVaultHistoryResponse(TypedDict, total=False):
    """listVaultHistory response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListVaultHistoryQuery(TypedDict, total=False):
    """listVaultHistory query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]
    network: NotRequired[
        Literal[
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
            "Bitcoin",
            "BitcoinSignet",
            "BitcoinTestnet4",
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
        | list[
            Literal[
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
                "Bitcoin",
                "BitcoinSignet",
                "BitcoinTestnet4",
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
        ]
    ]
    tid: NotRequired[str | list[str]]
    kind: NotRequired[
        Literal["IncomingTransfer", "OutgoingTransfer", "LockCreated", "LockDeleted"]
        | list[Literal["IncomingTransfer", "OutgoingTransfer", "LockCreated", "LockDeleted"]]
    ]


class ListVaultQuarantinesResponse(TypedDict, total=False):
    """listVaultQuarantines response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListVaultQuarantinesQuery(TypedDict, total=False):
    """listVaultQuarantines query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]
    network: NotRequired[str]


class ReleaseQuarantineRequest(TypedDict, total=False):
    """releaseQuarantine request body."""

    reason: NotRequired[str]


class ReleaseQuarantineResponse(TypedDict, total=False):
    """releaseQuarantine response."""

    id: str
    vaultId: str
    quarantineId: str
    network: str
    transactionHash: str
    kytResult: NotRequired[dict[str, Any]]
    requester: dict[str, Any]
    reason: NotRequired[str]
    rejectionReason: NotRequired[str]
    status: Literal["Pending", "Executed", "Rejected"]
    approvalId: NotRequired[str]
    dateCreated: str


class ReleaseVaultLockResponse(TypedDict, total=False):
    """releaseVaultLock response."""

    id: str
    vaultId: str
    network: str
    tid: str
    amount: str
    owner: str
    externalId: NotRequired[str]
    reason: NotRequired[str]
    beneficiary: NotRequired[str]
    transferId: NotRequired[str]
    transferAmount: NotRequired[str]
    replacesLockId: NotRequired[str]
    replacedByLockId: NotRequired[str]
    dateCreated: str
    dateDeleted: NotRequired[str]


class TagVaultRequest(TypedDict, total=False):
    """tagVault request body."""

    tags: list[str]


class TagVaultResponse(TypedDict, total=False):
    """tagVault response."""

    pass


class UntagVaultRequest(TypedDict, total=False):
    """untagVault request body."""

    tags: list[str]


class UntagVaultResponse(TypedDict, total=False):
    """untagVault response."""

    pass


class TransferVaultLockRequest(TypedDict, total=False):
    """transferVaultLock request body."""

    amount: str


class TransferVaultLockResponse(TypedDict, total=False):
    """transferVaultLock response."""

    id: str
    walletId: str
    network: Literal[
        "Algorand",
        "AlgorandTestnet",
        "Aptos",
        "AptosTestnet",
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
        "Bitcoin",
        "BitcoinSignet",
        "BitcoinTestnet4",
        "BitcoinCash",
        "Bob",
        "BobSepolia",
        "Bsc",
        "BscTestnet",
        "Canton",
        "CantonTestnet",
        "Cardano",
        "CardanoPreprod",
        "Concordium",
        "ConcordiumTestnet",
        "Celo",
        "CeloSepolia",
        "Codex",
        "CodexSepolia",
        "CosmosHub4",
        "CosmosIcsTestnet",
        "Dogecoin",
        "DogecoinTestnet",
        "Ethereum",
        "EthereumClassic",
        "EthereumClassicMordor",
        "EthereumSepolia",
        "EthereumHoodi",
        "FlareC",
        "FlareCCoston2",
        "FlowEvm",
        "FlowEvmTestnet",
        "Hedera",
        "HederaTestnet",
        "HyperEvm",
        "HyperEvmTestnet",
        "Ink",
        "InkSepolia",
        "InternetComputer",
        "Ion",
        "IonTestnet",
        "Iota",
        "IotaTestnet",
        "Kusama",
        "KusamaAssetHub",
        "Litecoin",
        "LitecoinTestnet",
        "Monad",
        "MonadTestnet",
        "Movement",
        "MovementTestnet",
        "Near",
        "NearTestnet",
        "Optimism",
        "OptimismSepolia",
        "Origyn",
        "Plasma",
        "PlasmaTestnet",
        "Plume",
        "PlumeSepolia",
        "Paseo",
        "PaseoAssetHub",
        "Polkadot",
        "PolkadotAssetHub",
        "Polygon",
        "PolygonAmoy",
        "Polymesh",
        "PolymeshTestnet",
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
        "Starknet",
        "StarknetSepolia",
        "Stellar",
        "StellarTestnet",
        "Sui",
        "SuiTestnet",
        "Tezos",
        "TezosShadownet",
        "Tempo",
        "TempoModerato",
        "Tsc",
        "TscTestnet1",
        "Ton",
        "TonTestnet",
        "Tron",
        "TronNile",
        "Westend",
        "WestendAssetHub",
        "Xdc",
        "XdcApothem",
        "XLayer",
        "XLayerSepolia",
        "XrpLedger",
        "XrpLedgerTestnet",
    ]
    requester: dict[str, Any]
    requestBody: dict[str, Any]
    metadata: dict[str, Any]
    status: Literal["Pending", "Executing", "Broadcasted", "Confirmed", "Failed", "Rejected"]
    reason: NotRequired[str]
    debugTrace: NotRequired[dict[str, Any]]
    txHash: NotRequired[str]
    fee: NotRequired[str]
    dateRequested: str
    datePolicyResolved: NotRequired[str]
    dateBroadcasted: NotRequired[str]
    dateConfirmed: NotRequired[str]
    approvalId: NotRequired[str]
    externalId: NotRequired[str]
    feeSponsorId: NotRequired[str]
    replacementId: NotRequired[str]
    details: NotRequired[dict[str, Any]]


class ReplaceVaultLockRequest(TypedDict, total=False):
    """replaceVaultLock request body."""

    amount: str
    reason: NotRequired[str]


class ReplaceVaultLockResponse(TypedDict, total=False):
    """replaceVaultLock response."""

    id: str
    vaultId: str
    network: str
    tid: str
    amount: str
    owner: str
    externalId: NotRequired[str]
    reason: NotRequired[str]
    beneficiary: NotRequired[str]
    transferId: NotRequired[str]
    transferAmount: NotRequired[str]
    replacesLockId: NotRequired[str]
    replacedByLockId: NotRequired[str]
    dateCreated: str
    dateDeleted: NotRequired[str]
