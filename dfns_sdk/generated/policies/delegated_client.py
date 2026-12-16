"""Delegated client for the policies domain."""

import json
from typing import Any, cast

from typing_extensions import deprecated

from ..._internal import HttpClient
from ...base_auth_api import BaseAuthApi, SignUserActionChallengeRequest, UserActionChallengeResponse
from . import types as T


class DelegatedPoliciesClient:
    """
    Delegated client for policies operations.

    This client separates user action signing into _init() and _complete() method pairs,
    allowing external systems to handle the signing process.
    """

    def __init__(self, http_client: HttpClient):
        self._http = http_client

    def get_policy(self, policy_id: str) -> T.GetPolicyResponse:
        """
        Get Policy.

        Retrieve information about a specific policy.

        Args:
            policy_id: Path parameter.

        Returns:
            T.GetPolicyResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/v2/policies/{policyId}",
            path_params={"policyId": policy_id},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetPolicyResponse, response)

    def update_policy_init(self, policy_id: str, body: dict[str, Any]) -> UserActionChallengeResponse:
        """
        Initialize Update Policy.

        Creates a user action challenge for external signing.

        Args:
            policy_id: Path parameter.
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/v2/policies/{policyId}"
        path = path.replace("{policyId}", str(policy_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def update_policy_complete(
        self, policy_id: str, body: dict[str, Any], signed_challenge: SignUserActionChallengeRequest
    ) -> dict[str, Any]:
        """
        Complete Update Policy.

        Submits the signed challenge and makes the API request.

        Args:
            policy_id: Path parameter.
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            dict[str, Any]: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/v2/policies/{policyId}",
            path_params={"policyId": policy_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(dict[str, Any], response)

    def delete_policy_init(self, policy_id: str) -> UserActionChallengeResponse:
        """
        Initialize Delete Policy.

        Creates a user action challenge for external signing.

        Args:
            policy_id: Path parameter.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/v2/policies/{policyId}"
        path = path.replace("{policyId}", str(policy_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="DELETE",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    @deprecated("Use delete_policy_init instead.")
    def archive_policy_init(self, policy_id: str) -> UserActionChallengeResponse:
        """Deprecated: use delete_policy_init instead."""
        return self.delete_policy_init(policy_id=policy_id)

    def delete_policy_complete(
        self, policy_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> dict[str, Any]:
        """
        Complete Delete Policy.

        Submits the signed challenge and makes the API request.

        Args:
            policy_id: Path parameter.
            signed_challenge: The signed challenge from external signing.

        Returns:
            dict[str, Any]: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="DELETE",
            path="/v2/policies/{policyId}",
            path_params={"policyId": policy_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(dict[str, Any], response)

    @deprecated("Use delete_policy_complete instead.")
    def archive_policy_complete(
        self, policy_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> dict[str, Any]:
        """Deprecated: use delete_policy_complete instead."""
        return self.delete_policy_complete(policy_id=policy_id, signed_challenge=signed_challenge)

    def create_approval_decision_init(
        self, approval_id: str, body: T.CreateApprovalDecisionRequest
    ) -> UserActionChallengeResponse:
        """
        Initialize Create Approval Decision.

        Creates a user action challenge for external signing.

        Args:
            approval_id: Path parameter.
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/v2/policy-approvals/{approvalId}/decisions"
        path = path.replace("{approvalId}", str(approval_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def create_approval_decision_complete(
        self, approval_id: str, body: T.CreateApprovalDecisionRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.CreateApprovalDecisionResponse:
        """
        Complete Create Approval Decision.

        Submits the signed challenge and makes the API request.

        Args:
            approval_id: Path parameter.
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.CreateApprovalDecisionResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/v2/policy-approvals/{approvalId}/decisions",
            path_params={"approvalId": approval_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.CreateApprovalDecisionResponse, response)

    def list_policies(self, query: T.ListPoliciesQuery | None = None) -> T.ListPoliciesResponse:
        """
        List Policies.

        Retrieve the list of policies on your organization.

        Args:
            query: Query parameters.

        Returns:
            T.ListPoliciesResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/v2/policies",
            path_params={},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListPoliciesResponse, response)

    def create_policy_init(self, body: dict[str, Any]) -> UserActionChallengeResponse:
        """
        Initialize Create Policy.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/v2/policies"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def create_policy_complete(
        self, body: dict[str, Any], signed_challenge: SignUserActionChallengeRequest
    ) -> dict[str, Any]:
        """
        Complete Create Policy.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            dict[str, Any]: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/v2/policies",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(dict[str, Any], response)

    def get_sumsub_travel_rule_public_key(self) -> T.GetSumsubTravelRulePublicKeyResponse:
        """
        Get Sumsub Travel Rule public key.

        Retrieve the RSA public key (JWK, RFC 7517) of the org's Sumsub Travel Rule integration. Use it to JWE-encrypt (RSA-OAEP-256 / A256GCM, compact serialization) the JWS-signed IVMS101 payload client-side before submitting a transfer screened by a Sumsub Travel Rule policy. Requires Travel Rule to be enabled for the tenant and an activated Sumsub integration on the org.

        Returns:
            T.GetSumsubTravelRulePublicKeyResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/v2/policies/travel-rule/sumsub/public-key",
            path_params={},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetSumsubTravelRulePublicKeyResponse, response)

    def get_approval(self, approval_id: str) -> T.GetApprovalResponse:
        """
        Get Approval.

        Retrieve information about a specific approval request.

        Args:
            approval_id: Path parameter.

        Returns:
            T.GetApprovalResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/v2/policy-approvals/{approvalId}",
            path_params={"approvalId": approval_id},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetApprovalResponse, response)

    def list_approvals(self, query: T.ListApprovalsQuery | None = None) -> T.ListApprovalsResponse:
        """
        List Approvals.

        Retrieve the list of pending approval requests.

        Args:
            query: Query parameters.

        Returns:
            T.ListApprovalsResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/v2/policy-approvals",
            path_params={},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListApprovalsResponse, response)

    def lookup_sumsub_travel_rule_vasp(self, body: T.LookupSumsubTravelRuleVaspRequest) -> dict[str, Any]:
        """
        Look up the Sumsub Travel Rule VASP of a wallet address.

        Ask the org's Sumsub Travel Rule integration which VASP controls a counterparty wallet address on a network. Use the returned `vaspId` as `travelRule.beneficiaryVaspId` on a transfer screened by a Sumsub Travel Rule policy. `found: false` means Sumsub could not attribute the address (it may still be hosted). Read-only, so no user action signature is required. Requires Travel Rule to be enabled for the tenant, an activated Sumsub integration on the org, and wallet attribution enabled on the org's Sumsub account.

        Args:
            body: Request body.

        Returns:
            dict[str, Any]: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/v2/policies/travel-rule/sumsub/vasp-lookup",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(dict[str, Any], response)
