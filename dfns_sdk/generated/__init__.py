"""Generated domain clients."""

from .address_watches import AddressWatchesClient, DelegatedAddressWatchesClient
from .allocations import AllocationsClient, DelegatedAllocationsClient
from .auth import AuthClient, DelegatedAuthClient
from .exchanges import DelegatedExchangesClient, ExchangesClient
from .fee_sponsors import DelegatedFeeSponsorsClient, FeeSponsorsClient
from .keys import DelegatedKeysClient, KeysClient
from .networks import DelegatedNetworksClient, NetworksClient
from .payins import DelegatedPayinsClient, PayinsClient
from .payouts import DelegatedPayoutsClient, PayoutsClient
from .permissions import DelegatedPermissionsClient, PermissionsClient
from .policies import DelegatedPoliciesClient, PoliciesClient
from .signers import DelegatedSignersClient, SignersClient
from .staking import DelegatedStakingClient, StakingClient
from .swaps import DelegatedSwapsClient, SwapsClient
from .tenant import DelegatedTenantClient, TenantClient
from .vaults import DelegatedVaultsClient, VaultsClient
from .verified_assets import DelegatedVerifiedAssetsClient, VerifiedAssetsClient
from .wallets import DelegatedWalletsClient, WalletsClient
from .webhooks import DelegatedWebhooksClient, WebhooksClient

__all__ = [
    "AddressWatchesClient",
    "DelegatedAddressWatchesClient",
    "AllocationsClient",
    "DelegatedAllocationsClient",
    "AuthClient",
    "DelegatedAuthClient",
    "ExchangesClient",
    "DelegatedExchangesClient",
    "FeeSponsorsClient",
    "DelegatedFeeSponsorsClient",
    "KeysClient",
    "DelegatedKeysClient",
    "NetworksClient",
    "DelegatedNetworksClient",
    "PayinsClient",
    "DelegatedPayinsClient",
    "PayoutsClient",
    "DelegatedPayoutsClient",
    "PermissionsClient",
    "DelegatedPermissionsClient",
    "PoliciesClient",
    "DelegatedPoliciesClient",
    "SignersClient",
    "DelegatedSignersClient",
    "StakingClient",
    "DelegatedStakingClient",
    "SwapsClient",
    "DelegatedSwapsClient",
    "TenantClient",
    "DelegatedTenantClient",
    "VaultsClient",
    "DelegatedVaultsClient",
    "VerifiedAssetsClient",
    "DelegatedVerifiedAssetsClient",
    "WalletsClient",
    "DelegatedWalletsClient",
    "WebhooksClient",
    "DelegatedWebhooksClient",
]
