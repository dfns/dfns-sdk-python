"""Client for the permissions domain."""

from typing import cast

from typing_extensions import deprecated

from ..._internal import HttpClient
from . import types as T


class PermissionsClient:
    """Client for permissions operations."""

    def __init__(self, http_client: HttpClient):
        self._http = http_client

    def archive_permission(self, permission_id: str, body: T.ArchivePermissionRequest) -> T.ArchivePermissionResponse:
        """
                Archive Permission.

                @deprecated in favor of "deletePermission".
        Deletes a permission (aka "Role").

                Args:
                    permission_id: ID of the permission (also referred to as "role" in the dashboard).
                    body: Request body.

                Returns:
                    T.ArchivePermissionResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="PUT",
            path="/permissions/{permissionId}/archive",
            path_params={"permissionId": permission_id},
            query_params=None,
            body=body,
            requires_signature=True,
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

    def update_permission(self, permission_id: str, body: T.UpdatePermissionRequest) -> T.UpdatePermissionResponse:
        """
        Update Permission.

        Updates the name or operations of an existing permission (role).

        Args:
            permission_id: ID of the permission (also referred to as "role" in the dashboard).
            body: Request body.

        Returns:
            T.UpdatePermissionResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="PUT",
            path="/permissions/{permissionId}",
            path_params={"permissionId": permission_id},
            query_params=None,
            body=body,
            requires_signature=True,
        )
        return cast(T.UpdatePermissionResponse, response)

    def delete_permission(self, permission_id: str) -> T.DeletePermissionResponse:
        """
        Delete Permission.

        Deletes a permission (aka "Role").

        Args:
            permission_id: ID of the permission (also referred to as "role" in the dashboard).

        Returns:
            T.DeletePermissionResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="DELETE",
            path="/permissions/{permissionId}",
            path_params={"permissionId": permission_id},
            query_params=None,
            body=None,
            requires_signature=True,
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

    def assign_permission(self, permission_id: str, body: T.AssignPermissionRequest) -> T.AssignPermissionResponse:
        """
        Assign Permission.

        Assigns a permission (role) to an identity (user, PAT, service account or user group), granting it access to the operations defined in the permission. Returns the assignment on success (200), or a pending change request if approval is required (202).

        Args:
            permission_id: ID of the permission (also referred to as "role" in the dashboard).
            body: Request body.

        Returns:
            T.AssignPermissionResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/permissions/{permissionId}/assignments",
            path_params={"permissionId": permission_id},
            query_params=None,
            body=body,
            requires_signature=True,
        )
        return cast(T.AssignPermissionResponse, response)

    @deprecated("Use assign_permission instead.")
    def create_assignment(self, permission_id: str, body: T.AssignPermissionRequest) -> T.AssignPermissionResponse:
        """Deprecated: use assign_permission instead."""
        return self.assign_permission(permission_id=permission_id, body=body)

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

    def create_permission(self, body: T.CreatePermissionRequest) -> T.CreatePermissionResponse:
        """
        Create Permission.

        Creates a new permission (also referred to as "role" in the dashboard) that grants access to the specified API operations.

        Args:
            body: Request body.

        Returns:
            T.CreatePermissionResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/permissions",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=True,
        )
        return cast(T.CreatePermissionResponse, response)

    def revoke_permission(self, permission_id: str, assignment_id: str, body: T.RevokePermissionRequest) -> None:
        """
        Revoke Permission.

        Revokes a permission (role) assignment, removing the identity's access to the operations granted by the permission.

        Args:
            permission_id: ID of the permission (also referred to as "role" in the dashboard).
            assignment_id: ID of the permission assignment.
            body: Request body.
        """  # noqa: E501
        self._http.request(
            method="DELETE",
            path="/permissions/{permissionId}/assignments/{assignmentId}",
            path_params={"permissionId": permission_id, "assignmentId": assignment_id},
            query_params=None,
            body=body,
            requires_signature=True,
        )

    @deprecated("Use revoke_permission instead.")
    def delete_assignment(self, permission_id: str, assignment_id: str, body: T.RevokePermissionRequest) -> None:
        """Deprecated: use revoke_permission instead."""
        return self.revoke_permission(permission_id=permission_id, assignment_id=assignment_id, body=body)
