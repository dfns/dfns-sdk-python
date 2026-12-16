"""Delegated client for the permissions domain."""

import json
from typing import cast

from typing_extensions import deprecated

from ..._internal import HttpClient
from ...base_auth_api import BaseAuthApi, SignUserActionChallengeRequest, UserActionChallengeResponse
from . import types as T


class DelegatedPermissionsClient:
    """
    Delegated client for permissions operations.

    This client separates user action signing into _init() and _complete() method pairs,
    allowing external systems to handle the signing process.
    """

    def __init__(self, http_client: HttpClient):
        self._http = http_client

    def archive_permission_init(
        self, permission_id: str, body: T.ArchivePermissionRequest
    ) -> UserActionChallengeResponse:
        """
        Initialize Archive Permission.

        Creates a user action challenge for external signing.

        Args:
            permission_id: ID of the permission (also referred to as "role" in the dashboard).
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/permissions/{permissionId}/archive"
        path = path.replace("{permissionId}", str(permission_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def archive_permission_complete(
        self, permission_id: str, body: T.ArchivePermissionRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.ArchivePermissionResponse:
        """
        Complete Archive Permission.

        Submits the signed challenge and makes the API request.

        Args:
            permission_id: ID of the permission (also referred to as "role" in the dashboard).
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.ArchivePermissionResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/permissions/{permissionId}/archive",
            path_params={"permissionId": permission_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.ArchivePermissionResponse, response)

    def get_permission(self, permission_id: str) -> T.GetPermissionResponse:
        """
        Get Permission.

        Retrieves a permission (role) by ID, including any pending change request.

        Args:
            permission_id: ID of the permission (also referred to as "role" in the dashboard).

        Returns:
            T.GetPermissionResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/permissions/{permissionId}",
            path_params={"permissionId": permission_id},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetPermissionResponse, response)

    def update_permission_init(
        self, permission_id: str, body: T.UpdatePermissionRequest
    ) -> UserActionChallengeResponse:
        """
        Initialize Update Permission.

        Creates a user action challenge for external signing.

        Args:
            permission_id: ID of the permission (also referred to as "role" in the dashboard).
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/permissions/{permissionId}"
        path = path.replace("{permissionId}", str(permission_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def update_permission_complete(
        self, permission_id: str, body: T.UpdatePermissionRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.UpdatePermissionResponse:
        """
        Complete Update Permission.

        Submits the signed challenge and makes the API request.

        Args:
            permission_id: ID of the permission (also referred to as "role" in the dashboard).
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.UpdatePermissionResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/permissions/{permissionId}",
            path_params={"permissionId": permission_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.UpdatePermissionResponse, response)

    def delete_permission_init(self, permission_id: str) -> UserActionChallengeResponse:
        """
        Initialize Delete Permission.

        Creates a user action challenge for external signing.

        Args:
            permission_id: ID of the permission (also referred to as "role" in the dashboard).

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/permissions/{permissionId}"
        path = path.replace("{permissionId}", str(permission_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="DELETE",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def delete_permission_complete(
        self, permission_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.DeletePermissionResponse:
        """
        Complete Delete Permission.

        Submits the signed challenge and makes the API request.

        Args:
            permission_id: ID of the permission (also referred to as "role" in the dashboard).
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.DeletePermissionResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="DELETE",
            path="/permissions/{permissionId}",
            path_params={"permissionId": permission_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.DeletePermissionResponse, response)

    def list_assignments(
        self, permission_id: str, query: T.ListAssignmentsQuery | None = None
    ) -> T.ListAssignmentsResponse:
        """
        List Permission Assignments.

        Lists all permission (role) assignments for a given permission.

        Args:
            permission_id: ID of the permission (also referred to as "role" in the dashboard).
            query: Query parameters.

        Returns:
            T.ListAssignmentsResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/permissions/{permissionId}/assignments",
            path_params={"permissionId": permission_id},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListAssignmentsResponse, response)

    @deprecated("Use list_assignments instead.")
    def list_permission_assignments(
        self, permission_id: str, query: T.ListAssignmentsQuery | None = None
    ) -> T.ListAssignmentsResponse:
        """Deprecated: use list_assignments instead."""
        return self.list_assignments(permission_id=permission_id, query=query)

    def assign_permission_init(
        self, permission_id: str, body: T.AssignPermissionRequest
    ) -> UserActionChallengeResponse:
        """
        Initialize Assign Permission.

        Creates a user action challenge for external signing.

        Args:
            permission_id: ID of the permission (also referred to as "role" in the dashboard).
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/permissions/{permissionId}/assignments"
        path = path.replace("{permissionId}", str(permission_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    @deprecated("Use assign_permission_init instead.")
    def create_assignment_init(
        self, permission_id: str, body: T.AssignPermissionRequest
    ) -> UserActionChallengeResponse:
        """Deprecated: use assign_permission_init instead."""
        return self.assign_permission_init(permission_id=permission_id, body=body)

    def assign_permission_complete(
        self, permission_id: str, body: T.AssignPermissionRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.AssignPermissionResponse:
        """
        Complete Assign Permission.

        Submits the signed challenge and makes the API request.

        Args:
            permission_id: ID of the permission (also referred to as "role" in the dashboard).
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.AssignPermissionResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/permissions/{permissionId}/assignments",
            path_params={"permissionId": permission_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.AssignPermissionResponse, response)

    @deprecated("Use assign_permission_complete instead.")
    def create_assignment_complete(
        self, permission_id: str, body: T.AssignPermissionRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.AssignPermissionResponse:
        """Deprecated: use assign_permission_complete instead."""
        return self.assign_permission_complete(
            permission_id=permission_id, body=body, signed_challenge=signed_challenge
        )

    def list_permissions(self, query: T.ListPermissionsQuery | None = None) -> T.ListPermissionsResponse:
        """
        List Permissions.

        Lists all permissions (roles) in the organization.

        Args:
            query: Query parameters.

        Returns:
            T.ListPermissionsResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/permissions",
            path_params={},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListPermissionsResponse, response)

    def create_permission_init(self, body: T.CreatePermissionRequest) -> UserActionChallengeResponse:
        """
        Initialize Create Permission.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/permissions"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def create_permission_complete(
        self, body: T.CreatePermissionRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.CreatePermissionResponse:
        """
        Complete Create Permission.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.CreatePermissionResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/permissions",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.CreatePermissionResponse, response)

    def revoke_permission_init(
        self, permission_id: str, assignment_id: str, body: T.RevokePermissionRequest
    ) -> UserActionChallengeResponse:
        """
        Initialize Revoke Permission.

        Creates a user action challenge for external signing.

        Args:
            permission_id: ID of the permission (also referred to as "role" in the dashboard).
            assignment_id: ID of the permission assignment.
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/permissions/{permissionId}/assignments/{assignmentId}"
        path = path.replace("{permissionId}", str(permission_id))
        path = path.replace("{assignmentId}", str(assignment_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="DELETE",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    @deprecated("Use revoke_permission_init instead.")
    def delete_assignment_init(
        self, permission_id: str, assignment_id: str, body: T.RevokePermissionRequest
    ) -> UserActionChallengeResponse:
        """Deprecated: use revoke_permission_init instead."""
        return self.revoke_permission_init(permission_id=permission_id, assignment_id=assignment_id, body=body)

    def revoke_permission_complete(
        self,
        permission_id: str,
        assignment_id: str,
        body: T.RevokePermissionRequest,
        signed_challenge: SignUserActionChallengeRequest,
    ) -> None:
        """
        Complete Revoke Permission.

        Submits the signed challenge and makes the API request.

        Args:
            permission_id: ID of the permission (also referred to as "role" in the dashboard).
            assignment_id: ID of the permission assignment.
            body: Request body.
            signed_challenge: The signed challenge from external signing.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        self._http.request_with_user_action(
            method="DELETE",
            path="/permissions/{permissionId}/assignments/{assignmentId}",
            path_params={"permissionId": permission_id, "assignmentId": assignment_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )

    @deprecated("Use revoke_permission_complete instead.")
    def delete_assignment_complete(
        self,
        permission_id: str,
        assignment_id: str,
        body: T.RevokePermissionRequest,
        signed_challenge: SignUserActionChallengeRequest,
    ) -> None:
        """Deprecated: use revoke_permission_complete instead."""
        return self.revoke_permission_complete(
            permission_id=permission_id, assignment_id=assignment_id, body=body, signed_challenge=signed_challenge
        )
