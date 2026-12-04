"""Types for the keys domain."""

from typing import Any, Literal, TypedDict

from typing_extensions import NotRequired


class ListKeysResponse(TypedDict, total=False):
    """listKeys response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListKeysQuery(TypedDict, total=False):
    """listKeys query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]
    owner: NotRequired[str]


class CreateKeyRequest(TypedDict, total=False):
    """createKey request body."""

    scheme: Literal["ECDSA", "EdDSA", "Schnorr"]
    curve: Literal["ed25519", "secp256k1", "stark"]
    name: NotRequired[str]
    masterKey: NotRequired[bool]
    deriveFrom: NotRequired[dict[str, Any]]
    storeId: NotRequired[str]
    delegateTo: NotRequired[str]
    delayDelegation: NotRequired[bool]


class CreateKeyResponse(TypedDict, total=False):
    """createKey response."""

    id: str
    scheme: Literal["ECDSA", "EdDSA", "Schnorr"]
    curve: Literal["ed25519", "secp256k1", "stark"]
    publicKey: str
    masterKey: NotRequired[bool]
    derivedFrom: NotRequired[dict[str, Any]]
    name: NotRequired[str]
    status: Literal["Active", "Archived"]
    custodial: bool
    dateCreated: str
    imported: NotRequired[bool]
    exported: NotRequired[bool]
    dateExported: NotRequired[str]
    dateDeleted: NotRequired[str]


class DelegateKeyRequest(TypedDict, total=False):
    """delegateKey request body."""

    delegateTo: str


class DelegateKeyResponse(TypedDict, total=False):
    """delegateKey response."""

    keyId: str
    status: Literal["Delegated"]


class GetKeyResponse(TypedDict, total=False):
    """getKey response."""

    id: str
    scheme: Literal["ECDSA", "EdDSA", "Schnorr"]
    curve: Literal["ed25519", "secp256k1", "stark"]
    publicKey: str
    masterKey: NotRequired[bool]
    derivedFrom: NotRequired[dict[str, Any]]
    name: NotRequired[str]
    status: Literal["Active", "Archived"]
    custodial: bool
    dateCreated: str
    imported: NotRequired[bool]
    exported: NotRequired[bool]
    dateExported: NotRequired[str]
    dateDeleted: NotRequired[str]
    wallets: list[dict[str, Any]]
    store: dict[str, Any]


class UpdateKeyRequest(TypedDict, total=False):
    """updateKey request body."""

    name: Any


class UpdateKeyResponse(TypedDict, total=False):
    """updateKey response."""

    id: str
    scheme: Literal["ECDSA", "EdDSA", "Schnorr"]
    curve: Literal["ed25519", "secp256k1", "stark"]
    publicKey: str
    masterKey: NotRequired[bool]
    derivedFrom: NotRequired[dict[str, Any]]
    name: NotRequired[str]
    status: Literal["Active", "Archived"]
    custodial: bool
    dateCreated: str
    imported: NotRequired[bool]
    exported: NotRequired[bool]
    dateExported: NotRequired[str]
    dateDeleted: NotRequired[str]


class DeleteKeyResponse(TypedDict, total=False):
    """deleteKey response."""

    id: str
    scheme: Literal["ECDSA", "EdDSA", "Schnorr"]
    curve: Literal["ed25519", "secp256k1", "stark"]
    publicKey: str
    masterKey: NotRequired[bool]
    derivedFrom: NotRequired[dict[str, Any]]
    name: NotRequired[str]
    status: Literal["Active", "Archived"]
    custodial: bool
    dateCreated: str
    imported: NotRequired[bool]
    exported: NotRequired[bool]
    dateExported: NotRequired[str]
    dateDeleted: NotRequired[str]


class DeriveKeyRequest(TypedDict, total=False):
    """deriveKey request body."""

    domain: str
    seed: str


class DeriveKeyResponse(TypedDict, total=False):
    """deriveKey response."""

    output: str


class ExportKeyRequest(TypedDict, total=False):
    """exportKey request body."""

    encryptionKey: str
    supportedSchemes: list[dict[str, Any]]


class ExportKeyResponse(TypedDict, total=False):
    """exportKey response."""

    publicKey: str
    protocol: Literal["CGGMP24", "FROST", "FROST_BITCOIN", "GLOW20_DH", "KU23"] | Literal["CGGMP21"]
    curve: Literal["ed25519", "secp256k1", "stark"]
    minSigners: float
    encryptedKeyShares: list[dict[str, Any]]


class ListSignaturesResponse(TypedDict, total=False):
    """listSignatures response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]
    keyId: str


class ListSignaturesQuery(TypedDict, total=False):
    """listSignatures query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]


class GenerateSignatureResponse(TypedDict, total=False):
    """generateSignature response."""

    id: str
    keyId: str
    requester: dict[str, Any]
    requestBody: dict[str, Any]
    status: Literal["Pending", "Executing", "Signed", "Confirmed", "Failed", "Rejected"]
    reason: NotRequired[str]
    signature: NotRequired[dict[str, Any]]
    signatures: NotRequired[list[dict[str, Any]]]
    signedData: NotRequired[str]
    network: NotRequired[
        Literal[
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
    ]
    txHash: NotRequired[str]
    fee: NotRequired[str]
    approvalId: NotRequired[str]
    dateRequested: str
    datePolicyResolved: NotRequired[str]
    dateSigned: NotRequired[str]
    dateConfirmed: NotRequired[str]
    externalId: NotRequired[str]
    details: NotRequired[dict[str, Any]]


class GetSignatureResponse(TypedDict, total=False):
    """getSignature response."""

    id: str
    keyId: str
    requester: dict[str, Any]
    requestBody: dict[str, Any]
    status: Literal["Pending", "Executing", "Signed", "Confirmed", "Failed", "Rejected"]
    reason: NotRequired[str]
    signature: NotRequired[dict[str, Any]]
    signatures: NotRequired[list[dict[str, Any]]]
    signedData: NotRequired[str]
    network: NotRequired[
        Literal[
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
    ]
    txHash: NotRequired[str]
    fee: NotRequired[str]
    approvalId: NotRequired[str]
    dateRequested: str
    datePolicyResolved: NotRequired[str]
    dateSigned: NotRequired[str]
    dateConfirmed: NotRequired[str]
    externalId: NotRequired[str]
    details: NotRequired[dict[str, Any]]


class ImportKeyRequest(TypedDict, total=False):
    """importKey request body."""

    name: NotRequired[str]
    curve: Literal["ed25519", "secp256k1", "stark"]
    protocol: Literal["CGGMP24", "FROST", "FROST_BITCOIN", "GLOW20_DH", "KU23"] | Literal["CGGMP21"]
    minSigners: int
    encryptedKeyShares: list[dict[str, Any]]
    masterKey: NotRequired[bool]


class ImportKeyResponse(TypedDict, total=False):
    """importKey response."""

    id: str
    scheme: Literal["ECDSA", "EdDSA", "Schnorr"]
    curve: Literal["ed25519", "secp256k1", "stark"]
    publicKey: str
    masterKey: NotRequired[bool]
    derivedFrom: NotRequired[dict[str, Any]]
    name: NotRequired[str]
    status: Literal["Active", "Archived"]
    custodial: bool
    dateCreated: str
    imported: NotRequired[bool]
    exported: NotRequired[bool]
    dateExported: NotRequired[str]
    dateDeleted: NotRequired[str]
