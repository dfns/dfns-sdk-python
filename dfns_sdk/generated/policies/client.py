"""Client for the policies domain."""

from typing import Any, cast

from typing_extensions import deprecated

from ..._internal import HttpClient
from . import types as T


class PoliciesClient:
    """Client for policies operations."""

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

    def update_policy(self, policy_id: str, body: dict[str, Any]) -> dict[str, Any]:
        """
        Update Policy.

        Update an existing policy. The policy status is not editable through this endpoint: the update body has no `status` field. To deactivate a policy, use the Delete Policy endpoint, which archives it.

        Args:
            policy_id: Path parameter.
            body: Request body.

        Returns:
            dict[str, Any]: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="PUT",
            path="/v2/policies/{policyId}",
            path_params={"policyId": policy_id},
            query_params=None,
            body=body,
            requires_signature=True,
        )
        return cast(dict[str, Any], response)

    def delete_policy(self, policy_id: str) -> dict[str, Any]:
        """
        Delete Policy.

        Delete an existing policy. The policy is archived, not erased: its status becomes `Archived`, it stops applying to new activities, and it can still be read with Get Policy.

        Args:
            policy_id: Path parameter.

        Returns:
            dict[str, Any]: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="DELETE",
            path="/v2/policies/{policyId}",
            path_params={"policyId": policy_id},
            query_params=None,
            body=None,
            requires_signature=True,
        )
        return cast(dict[str, Any], response)

    @deprecated("Use delete_policy instead.")
    def archive_policy(self, policy_id: str) -> dict[str, Any]:
        """Deprecated: use delete_policy instead."""
        return self.delete_policy(policy_id=policy_id)

    def create_approval_decision(
        self, approval_id: str, body: T.CreateApprovalDecisionRequest
    ) -> T.CreateApprovalDecisionResponse:
        """
        Create Approval Decision.

        Approve or Reject an Approval request.

        Args:
            approval_id: Path parameter.
            body: Request body.

        Returns:
            T.CreateApprovalDecisionResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/v2/policy-approvals/{approvalId}/decisions",
            path_params={"approvalId": approval_id},
            query_params=None,
            body=body,
            requires_signature=True,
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

    def create_policy(self, body: dict[str, Any]) -> dict[str, Any]:
        """
              Create Policy.

              Setup a new Policy for your organization.

        Every policy requires a rule to be specified. Upon policy evaluation, the configuration specified in the rule will be used to determine whether the policy should trigger or not for a given activity.

        By exposing controls on permissions and policies, Dfns enables the specification of an admin quorum to approve sensitive actions which could change system governance.   Note Dfns does not expose a separate "admin quorum" concept like some of our competitors - we simply enable this use case as another configuration of the policy engine itself.   This was chosen to promote flexibility as not every customer will have the same requirements around creating and managing admin quorums.

              Args:
                  body: Request body.

              Returns:
                  dict[str, Any]: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/v2/policies",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=True,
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
