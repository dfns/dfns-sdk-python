"""Types for the signers domain."""

from typing import Any, Literal, TypedDict

from typing_extensions import NotRequired


class CancelFleetOperationRequest(TypedDict, total=False):
    """cancelFleetOperation request body."""

    groupId: str
    reason: NotRequired[str]


class CancelFleetOperationResponse(TypedDict, total=False):
    """cancelFleetOperation response."""

    groupId: str
    storeId: str
    orgId: str
    status: Literal["Initialized", "InReview", "Rejected", "Approved", "Canceled"]
    createdBy: str
    submittedBy: Any
    dateSubmitted: Any
    reviewedBy: Any
    dateReviewed: Any
    canceledBy: Any
    dateCanceled: Any
    reason: Any
    dateCreated: str
    operations: list[dict[str, Any]]


class CreateAddMacUserInputRequest(TypedDict, total=False):
    """createAddMacUserInput request body."""

    kind: Literal["AddMacUser"]
    macTargetSerial: str
    hsmTargetSerial: str


class CreateAddProvisionerInputRequest(TypedDict, total=False):
    """createAddProvisionerInput request body."""

    kind: Literal["AddProvisioner"]
    yubikeySerial: str
    hsmTargetSerial: str


class CreateCloneInputRequest(TypedDict, total=False):
    """createCloneInput request body."""

    kind: Literal["Clone"]
    hsmSourceSerial: str
    hsmTargetSerial: str
    macTargetSerial: NotRequired[str]


class CreateGenesisInputRequest(TypedDict, total=False):
    """createGenesisInput request body."""

    kind: Literal["Genesis"]
    numProvisioners: int
    numOperational: int
    numSecp256k1: int
    numEd25519: int
    hsmGenesisSerial: str
    macGenesisSerial: NotRequired[str]
    hsmGenesisFirmwareVersion: NotRequired[Literal["2.4"]]
    debugOptions: NotRequired[dict[str, Any]]


class CreateKeyHarvestInputRequest(TypedDict, total=False):
    """createKeyHarvestInput request body."""

    kind: Literal["KeyHarvest"]
    hsmTargetSerial: str
    macTargetSerial: str
    macTargetUsername: str
    numSecp256k1: NotRequired[int]
    numEd25519: NotRequired[int]


class CreateOnchainSignInputRequest(TypedDict, total=False):
    """createOnchainSignInput request body."""

    pass


class CreateProofOfControlInputRequest(TypedDict, total=False):
    """createProofOfControlInput request body."""

    walletIds: list[str]


class ListKeyStoresResponse(TypedDict, total=False):
    """listKeyStores response."""

    items: list[dict[str, Any]]


class ListSignersResponse(TypedDict, total=False):
    """listSigners response."""

    clusters: list[dict[str, Any]]


class SubmitAddMacUserOutputRequest(TypedDict, total=False):
    """submitAddMacUserOutput request body."""

    fileChecksum: str
    outputJson: dict[str, Any]


class SubmitAddMacUserOutputResponse(TypedDict, total=False):
    """submitAddMacUserOutput response."""

    message: str


class SubmitAddProvisionerOutputRequest(TypedDict, total=False):
    """submitAddProvisionerOutput request body."""

    fileChecksum: str
    outputJson: dict[str, Any]


class SubmitAddProvisionerOutputResponse(TypedDict, total=False):
    """submitAddProvisionerOutput response."""

    message: str


class SubmitCloneOutputRequest(TypedDict, total=False):
    """submitCloneOutput request body."""

    fileChecksum: str
    outputJson: dict[str, Any]


class SubmitCloneOutputResponse(TypedDict, total=False):
    """submitCloneOutput response."""

    message: str


class SubmitGenesisOutputRequest(TypedDict, total=False):
    """submitGenesisOutput request body."""

    fileChecksum: str
    outputJson: dict[str, Any]


class SubmitGenesisOutputResponse(TypedDict, total=False):
    """submitGenesisOutput response."""

    message: str


class SubmitKeyHarvestOutputRequest(TypedDict, total=False):
    """submitKeyHarvestOutput request body."""

    fileChecksum: str
    outputJson: dict[str, Any]


class SubmitKeyHarvestOutputResponse(TypedDict, total=False):
    """submitKeyHarvestOutput response."""

    message: str


class SubmitOnchainSignOutputRequest(TypedDict, total=False):
    """submitOnchainSignOutput request body."""

    fileChecksum: str
    outputJson: dict[str, Any]


class SubmitOnchainSignOutputResponse(TypedDict, total=False):
    """submitOnchainSignOutput response."""

    status: Literal["success", "partial"]


class SubmitProofOfControlOutputRequest(TypedDict, total=False):
    """submitProofOfControlOutput request body."""

    fileChecksum: str
    outputJson: dict[str, Any]


class SubmitProofOfControlOutputResponse(TypedDict, total=False):
    """submitProofOfControlOutput response."""

    status: Literal["success", "partial"]
