"""Delegated client for the verified_assets domain."""

import json
from typing import cast

from ..._internal import HttpClient
from ...base_auth_api import BaseAuthApi, SignUserActionChallengeRequest, UserActionChallengeResponse
from . import types as T


class DelegatedVerifiedAssetsClient:
    """
    Delegated client for verified_assets operations.

    This client separates user action signing into _init() and _complete() method pairs,
    allowing external systems to handle the signing process.
    """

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

    def create_verified_asset_init(self, body: T.CreateVerifiedAssetRequest) -> UserActionChallengeResponse:
        """
        Initialize Create Verified Asset.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/verified-assets"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def create_verified_asset_complete(
        self, body: T.CreateVerifiedAssetRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.CreateVerifiedAssetResponse:
        """
        Complete Create Verified Asset.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.CreateVerifiedAssetResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/wallets/verified-assets",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.CreateVerifiedAssetResponse, response)

    def delete_verified_asset_init(self, verified_asset_id: str) -> UserActionChallengeResponse:
        """
        Initialize Delete Verified Asset.

        Creates a user action challenge for external signing.

        Args:
            verified_asset_id: Org verified asset id.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/verified-assets/{verifiedAssetId}"
        path = path.replace("{verifiedAssetId}", str(verified_asset_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="DELETE",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def delete_verified_asset_complete(
        self, verified_asset_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.DeleteVerifiedAssetResponse:
        """
        Complete Delete Verified Asset.

        Submits the signed challenge and makes the API request.

        Args:
            verified_asset_id: Org verified asset id.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.DeleteVerifiedAssetResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="DELETE",
            path="/wallets/verified-assets/{verifiedAssetId}",
            path_params={"verifiedAssetId": verified_asset_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.DeleteVerifiedAssetResponse, response)
