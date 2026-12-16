"""Client for the verified_assets domain."""

from typing import cast

from ..._internal import HttpClient
from . import types as T


class VerifiedAssetsClient:
    """Client for verified_assets operations."""

    def __init__(self, http_client: HttpClient):
        self._http = http_client

    def list_verified_assets(self, query: T.ListVerifiedAssetsQuery | None = None) -> T.ListVerifiedAssetsResponse:
        """
        List Verified Assets.

        Lists the tokens the org registered as verified.

        Args:
            query: Query parameters.

        Returns:
            T.ListVerifiedAssetsResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/wallets/verified-assets",
            path_params={},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListVerifiedAssetsResponse, response)

    def create_verified_asset(self, body: T.CreateVerifiedAssetRequest) -> T.CreateVerifiedAssetResponse:
        """
        Create Verified Asset.

        Registers a token as verified for the org. The name and symbol come from the token's on-chain metadata.

        Args:
            body: Request body.

        Returns:
            T.CreateVerifiedAssetResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/wallets/verified-assets",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=True,
        )
        return cast(T.CreateVerifiedAssetResponse, response)

    def delete_verified_asset(self, verified_asset_id: str) -> T.DeleteVerifiedAssetResponse:
        """
        Delete Verified Asset.

        Removes a token from the org verified assets.

        Args:
            verified_asset_id: Org verified asset id.

        Returns:
            T.DeleteVerifiedAssetResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="DELETE",
            path="/wallets/verified-assets/{verifiedAssetId}",
            path_params={"verifiedAssetId": verified_asset_id},
            query_params=None,
            body=None,
            requires_signature=True,
        )
        return cast(T.DeleteVerifiedAssetResponse, response)
