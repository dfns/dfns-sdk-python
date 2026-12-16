"""Delegated client for the auth domain."""

import json
from typing import Any, cast

from typing_extensions import deprecated

from ..._internal import HttpClient
from ...base_auth_api import BaseAuthApi, SignUserActionChallengeRequest, UserActionChallengeResponse
from . import types as T


class DelegatedAuthClient:
    """
    Delegated client for auth operations.

    This client separates user action signing into _init() and _complete() method pairs,
    allowing external systems to handle the signing process.
    """

    def __init__(self, http_client: HttpClient):
        self._http = http_client

    def create_user_action_signature(
        self, body: T.CreateUserActionSignatureRequest
    ) -> T.CreateUserActionSignatureResponse:
        """
                Create User Action Signature.

                Completes the user action signing process and provides a signing token that can be used to verify the user intended to perform the action.

        This is the first step of the [User Action Signing flow](https://docs.dfns.co/api-reference/auth/signing-flows).

        The type of credentials used to sign the action is determined by the `kind` field in the nested objects (`firstFactor` and `secondFactor`). Supported credential kinds are:
        * `Fido2`: User action is signed by a user's signing device using `WebAuthn`.
        * `Key`: User action is signed by a user's, or token's, private key.
        * `PasswordProtectedKey`: Login challenge is signed by the decrypted user's private key that was sent during [Create User Action Signature Challenge](https://docs.dfns.co/api-reference/auth/create-user-action-challenge) step.

                Args:
                    body: Request body.

                Returns:
                    T.CreateUserActionSignatureResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/action",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.CreateUserActionSignatureResponse, response)

    def create_user_action_challenge(
        self, body: T.CreateUserActionChallengeRequest
    ) -> T.CreateUserActionChallengeResponse:
        """
              Create User Action Challenge.

              Starts a user action signing session, returning a challenge that will be used to verify the user's intent to perform an action.

        This is the first step of the [User Action Signing flow](https://docs.dfns.co/api-reference/auth/signing-flows).

              Args:
                  body: Request body.

              Returns:
                  T.CreateUserActionChallengeResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/action/init",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.CreateUserActionChallengeResponse, response)

    def list_audit_logs(self, query: T.ListAuditLogsQuery) -> None:
        """
                List Audit Logs.

                Gets all signature events which have occurred in the over the timeframe. The time range is unbounded, but the export is capped at 100,000 rows. When the result is truncated, the `X-Dfns-Result-Truncated: true` response header is set and a trailing `# TRUNCATED ...` line is appended to the CSV; narrow the time range to retrieve all data.

        StartTime and EndTime are URL-encoded UTC ISO timestamps:
        `startTime=2025-08-29T02%3A46%3A40Z`
        `endTime=2025-09-01T02%3A46%3A40Z`

        An additional optional query parameter, `userId` can be specified to filter down events to a particular user. The API will return results found in CSV format.


        Dfns maintains a script which can be used for audit log signature validation: [WebAuthn Signature Verifier](https://github.com/dfns/dfns-sdk-python/tree/main/examples/verify-webauthn-signature)

                Args:
                    query: Query parameters.
        """  # noqa: E501
        self._http.request(
            method="GET",
            path="/auth/action/logs",
            path_params={},
            query_params=query,
            body=None,
            requires_signature=False,
        )

    def get_audit_log(self, id: str) -> T.GetAuditLogResponse:
        """
                Get Audit Log.

                Gets detailed information for a particular audit log. Specifically, the API returns the action performed, as well as the `firstFactorCredential` in which you will find the signature information required to validate it.

        Dfns maintains a script which can be used for audit log signature validation: [WebAuthn Signature Verifier](https://github.com/dfns/dfns-sdk-python/tree/main/examples/verify-webauthn-signature)

        The full signed action (request body and path) is returned for actions on routes that Dfns has marked as safe to expose. Every other event is returned with `payloadRedacted` set to `true`, whether or not its request carried a secret: `action` holds only the route (`server`, `method`, `path`) and the `summary`, its `payload` is replaced by `<redacted>`, and the signature material (`actionToken` and `firstFactorCredential.assertion`) is withheld. SIEM exports follow the same rule for the request body.

                Args:
                    id: Log id you need information about.

                Returns:
                    T.GetAuditLogResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/auth/action/logs/{id}",
            path_params={"id": id},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetAuditLogResponse, response)

    def list_credentials(self) -> T.ListCredentialsResponse:
        """
        List Credentials.

        List all credentials for a user.

        Returns:
            T.ListCredentialsResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/auth/credentials",
            path_params={},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListCredentialsResponse, response)

    def create_credential_init(self, body: dict[str, Any]) -> UserActionChallengeResponse:
        """
        Initialize Create Credential.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/credentials"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def create_credential_complete(
        self, body: dict[str, Any], signed_challenge: SignUserActionChallengeRequest
    ) -> T.CreateCredentialResponse:
        """
        Complete Create Credential.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.CreateCredentialResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/auth/credentials",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.CreateCredentialResponse, response)

    def create_credential_challenge(self, body: T.CreateCredentialChallengeRequest) -> dict[str, Any]:
        """
              Create Credential Challenge.

              Part of the flow [Create Credential Regular flow](https://docs.dfns.co/api-reference/auth/credentials#regular-flow).

        Starts a create user credential session, returning a challenge that will be used to verify the user's identity.

              Args:
                  body: Request body.

              Returns:
                  dict[str, Any]: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/credentials/init",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(dict[str, Any], response)

    def activate_credential_init(self, body: T.ActivateCredentialRequest) -> UserActionChallengeResponse:
        """
        Initialize Activate Credential.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/credentials/activate"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def activate_credential_complete(
        self, body: T.ActivateCredentialRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.ActivateCredentialResponse:
        """
        Complete Activate Credential.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.ActivateCredentialResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/auth/credentials/activate",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.ActivateCredentialResponse, response)

    def delete_credential_init(self, credential_uuid: str) -> UserActionChallengeResponse:
        """
        Initialize Delete Credential.

        Creates a user action challenge for external signing.

        Args:
            credential_uuid: Path parameter.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/credentials/{credentialUuid}"
        path = path.replace("{credentialUuid}", str(credential_uuid))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="DELETE",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    @deprecated("Use delete_credential_init instead.")
    def archive_credential_init(self, credential_uuid: str) -> UserActionChallengeResponse:
        """Deprecated: use delete_credential_init instead."""
        return self.delete_credential_init(credential_uuid=credential_uuid)

    def delete_credential_complete(
        self, credential_uuid: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.DeleteCredentialResponse:
        """
        Complete Delete Credential.

        Submits the signed challenge and makes the API request.

        Args:
            credential_uuid: Path parameter.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.DeleteCredentialResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="DELETE",
            path="/auth/credentials/{credentialUuid}",
            path_params={"credentialUuid": credential_uuid},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.DeleteCredentialResponse, response)

    @deprecated("Use delete_credential_complete instead.")
    def archive_credential_complete(
        self, credential_uuid: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.DeleteCredentialResponse:
        """Deprecated: use delete_credential_complete instead."""
        return self.delete_credential_complete(credential_uuid=credential_uuid, signed_challenge=signed_challenge)

    def deactivate_credential_init(self, body: T.DeactivateCredentialRequest) -> UserActionChallengeResponse:
        """
        Initialize Deactivate Credential.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/credentials/deactivate"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def deactivate_credential_complete(
        self, body: T.DeactivateCredentialRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.DeactivateCredentialResponse:
        """
        Complete Deactivate Credential.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.DeactivateCredentialResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/auth/credentials/deactivate",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.DeactivateCredentialResponse, response)

    def create_credential_code_init(self, body: T.CreateCredentialCodeRequest) -> UserActionChallengeResponse:
        """
        Initialize Create Credential Code.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/credentials/code"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def create_credential_code_complete(
        self, body: T.CreateCredentialCodeRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.CreateCredentialCodeResponse:
        """
        Complete Create Credential Code.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.CreateCredentialCodeResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/auth/credentials/code",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.CreateCredentialCodeResponse, response)

    def create_credential_challenge_with_code(self, body: T.CreateCredentialChallengeWithCodeRequest) -> dict[str, Any]:
        """
                Create Credential Challenge With Code.

                Part of the flow [Create Credential With Code](https://docs.dfns.co/api-reference/auth/credentials#create-credential-with-code-flow).

        Creates a credential challenge using a one time code-time-code. This challenge must then be signed by the new credential, before finalizing the flow.

                Args:
                    body: Request body.

                Returns:
                    dict[str, Any]: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/credentials/code/init",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(dict[str, Any], response)

    def create_credential_with_code(self, body: dict[str, Any]) -> T.CreateCredentialWithCodeResponse:
        """
                Create Credential With Code.

                Finalizes the flow [Create Credential With Code](https://docs.dfns.co/api-reference/auth/credentials#create-credential-with-code-flow).

        Adds a new credential to a user's account. This endpoint is similar to the [Create Credential](https://docs.dfns.co/api-reference/auth/create-credential) endpoint, except:
        * it does not need the user to be authenticated
        * it does not need user action signing
        * it will only work with the challenge gotten from the [Create Credential Challenge With Code](https://docs.dfns.co/api-reference/auth/create-credential-challenge-with-code) endpoint

                Args:
                    body: Request body.

                Returns:
                    T.CreateCredentialWithCodeResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/credentials/code/verify",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.CreateCredentialWithCodeResponse, response)

    def release_password_protected_key(
        self, body: T.ReleasePasswordProtectedKeyRequest
    ) -> T.ReleasePasswordProtectedKeyResponse:
        """
                Release Password Protected Key.

                Returns the encrypted private key of a version 2 password-protected key against a proof of the password, to sign a login or a user action challenge.

        Each proof is `HMAC-SHA256(passwordVerifier, challengeIdentifier)`, where `passwordVerifier` is derived from the password and the `salt` returned in the challenge, sealed in a secrets import session (Create Secrets Import Session).

        No authentication is needed: the challenge proves the right to try the password.

        - A login challenge must have been issued with a valid login code (or for a tenant where the login code is optional).
        - A user action challenge, e.g. after a page reload, must have been issued to a logged-in user, not to a personal access token or a service account.
        - Any other challenge is refused.

        Failed attempts are rate limited per user: each call counts as one attempt until a proof matches. The challenge is not consumed, so the client can retry it or use it to sign.

                Args:
                    body: Request body.

                Returns:
                    T.ReleasePasswordProtectedKeyResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/credentials/ppk/release",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.ReleasePasswordProtectedKeyResponse, response)

    def create_login_challenge(self, body: T.CreateLoginChallengeRequest) -> T.CreateLoginChallengeResponse:
        """
                Create Login Challenge.

                Start a user login session, returning a challenge that will be used to verify the user's identity.

        If the user has a credential of kind `PasswordProtectedKey` a temporary one time code needs to be passed in the `loginCode` field.

        If the user has at least one discoverable WebAuthn credential, `username` is optional (username-less flow).

                Args:
                    body: Request body.

                Returns:
                    T.CreateLoginChallengeResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/login/init",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.CreateLoginChallengeResponse, response)

    def delegated_login_init(self, body: T.DelegatedLoginRequest) -> UserActionChallengeResponse:
        """
        Initialize Delegated Login.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/login/delegated"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def delegated_login_complete(
        self, body: T.DelegatedLoginRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.DelegatedLoginResponse:
        """
        Complete Delegated Login.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.DelegatedLoginResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/auth/login/delegated",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.DelegatedLoginResponse, response)

    def login(self, body: T.LoginRequest) -> dict[str, Any]:
        """
                Complete User Login.

                Completes the login process and provides the authenticated user with their authentication token.

        The type of credentials used to login is determined by the `kind` field in the nested objects (`firstFactor` and `secondFactor`). Supported credential kinds are:
        * `Fido2`: Login challenge is signed by a user's signing device using `WebAuthn`.
        * `Key`: Login challenge is signed by a user's private key.
        * `PasswordProtectedKey`: Login challenge is signed by the decrypted user's private key that was sent during the [Create Login Challenge](https://docs.dfns.co/api-reference/auth/create-login-challenge) step.

                Args:
                    body: Request body.

                Returns:
                    dict[str, Any]: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/login",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(dict[str, Any], response)

    @deprecated("Use login instead.")
    def complete_user_login(self, body: T.LoginRequest) -> dict[str, Any]:
        """Deprecated: use login instead."""
        return self.login(body=body)

    def logout(self, body: T.LogoutRequest) -> T.LogoutResponse:
        """
        Logout.

        Completes the user logout process.

        Args:
            body: Request body.

        Returns:
            T.LogoutResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="PUT",
            path="/auth/logout",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.LogoutResponse, response)

    def oidc_login_credentials(self, body: dict[str, Any]) -> T.OidcLoginCredentialsResponse:
        """
        Oidc Login Credentials.

        Registers the first credential for an OIDC-authenticated user, bootstrapping from the credential challenge issued by [Complete OIDC Login](/api-reference/auth/complete-oidc-login). Rejected if the user already has an active first-factor credential; use [Create Credential](/api-reference/auth/create-credential) in that case.

        Args:
            body: Request body.

        Returns:
            T.OidcLoginCredentialsResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/login/oidc/credentials",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.OidcLoginCredentialsResponse, response)

    def oidc_login(self, body: T.OidcLoginRequest) -> T.OidcLoginResponse:
        """
        Complete OIDC Login.

        Completes the OIDC login process by exchanging the authorization code obtained from the identity provider. Returns the user's authentication token; when the verified user has no active first-factor credential yet, the response also includes a credential challenge so the client can register one before performing any user-action-signed operation.

        Args:
            body: Request body.

        Returns:
            T.OidcLoginResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/login/oidc",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.OidcLoginResponse, response)

    @deprecated("Use oidc_login instead.")
    def complete_oidc_login(self, body: T.OidcLoginRequest) -> T.OidcLoginResponse:
        """Deprecated: use oidc_login instead."""
        return self.oidc_login(body=body)

    def oidc_login_init(self, body: T.OidcLoginInitRequest) -> T.OidcLoginInitResponse:
        """
                Initiate OIDC Login.

                Initialize the OIDC login process by returning the identity provider authorization URL to redirect the user to.

        This is SSO where your identity provider also manages users, available on request: DFNS enables it for your organization or tenant. Users are created on their first sign-in, and their roles and group memberships follow your identity provider's role claims at each login. For standard SSO configured in the dashboard, use [Initiate SSO Login](https://docs.dfns.co/api-reference/auth/initiate-sso-login). Pass exactly one of `orgId` or `tenantId`.

                Args:
                    body: Request body.

                Returns:
                    T.OidcLoginInitResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/login/oidc/init",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.OidcLoginInitResponse, response)

    @deprecated("Use oidc_login_init instead.")
    def initiate_oidc_login(self, body: T.OidcLoginInitRequest) -> T.OidcLoginInitResponse:
        """Deprecated: use oidc_login_init instead."""
        return self.oidc_login_init(body=body)

    def send_login_code(self, body: T.SendLoginCodeRequest) -> T.SendLoginCodeResponse:
        """
                Send Login Code.

                Sends a temporary one time code to the user that can be used during login flow.

        If the user has a credential of kind `PasswordProtectedKey` a temporary one time code needs to be passed in the `loginCode` field. That's because the [Create Login Challenge](https://docs.dfns.co/api-reference/auth/create-login-challenge) is unauthenticated and returns the encrypted private key of the user. So we need a first step to verify the identity of the user to prevent anybody from fetching the encrypted private key and trying to brute force it offline.

                Args:
                    body: Request body.

                Returns:
                    T.SendLoginCodeResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/login/code",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.SendLoginCodeResponse, response)

    def social_login(self, body: T.SocialLoginRequest) -> T.SocialLoginResponse:
        """
                Social Login.

                Logs an end user in with a Google ID token and returns their authentication token.

        Only ID tokens issued by Google are accepted (issuer `accounts.google.com`). Tokens from any other identity provider are rejected with `401` "ID Token issued by unsupported issuer". To use your own identity provider for end users, authenticate them in your application and use [Delegated Login](https://docs.dfns.co/api-reference/auth/delegated-login) instead.

        The user must have registered with [Create Social Registration Challenge](https://docs.dfns.co/api-reference/auth/create-social-registration-challenge). DFNS matches the returning user by the token's `email` claim (their DFNS username) and checks that its `sub` claim matches the Google account used at registration. The response contains only `token`.

                Args:
                    body: Request body.

                Returns:
                    T.SocialLoginResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/login/social",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.SocialLoginResponse, response)

    def sso_login(self, body: T.SsoLoginRequest) -> T.SsoLoginResponse:
        """
        Complete SSO Login.

        Completes the SSO login process by exchanging the authorization code obtained from the identity provider for the user's authentication token.

        Args:
            body: Request body.

        Returns:
            T.SsoLoginResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/login/sso",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.SsoLoginResponse, response)

    @deprecated("Use sso_login instead.")
    def complete_sso_login(self, body: T.SsoLoginRequest) -> T.SsoLoginResponse:
        """Deprecated: use sso_login instead."""
        return self.sso_login(body=body)

    def sso_login_init(self, body: T.SsoLoginInitRequest) -> T.SsoLoginInitResponse:
        """
                Initiate SSO Login.

                Initialize the login process with SSO by returning the IdP URL to call.

        SSO is for employees (`CustomerEmployee`) of an organization that configured SSO in the dashboard (**Integrations** > **OpenID**). The user must already exist in the organization and have `isSSORequired` set. See [Set up SSO](https://docs.dfns.co/guides/set-up-sso).

                Args:
                    body: Request body.

                Returns:
                    T.SsoLoginInitResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/login/sso/init",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.SsoLoginInitResponse, response)

    @deprecated("Use sso_login_init instead.")
    def initiate_sso_login(self, body: T.SsoLoginInitRequest) -> T.SsoLoginInitResponse:
        """Deprecated: use sso_login_init instead."""
        return self.sso_login_init(body=body)

    def create_secrets_import_session(self) -> T.CreateSecretsImportSessionResponse:
        """
                Create Secrets Import Session.

                Starts a session to import secrets, that will be encrypted in-transit. Authentication is optional.

        With a valid access token, the session is bound to its user, and its secrets are accepted where that user sends sealed secrets, such as org or tenant settings. Without a token, or with an invalid or expired one, the session is bound to no user (`bindings.userId` is `null`).

        Version 2 password-protected keys only accept secrets of a session bound to no user, so start those sessions without a token: their `encryptedPrivateKey` and `passwordVerifier` at registration, recovery or credential creation, and the proofs of their release.

        All the secrets of one request are sealed with the same session, whose key is deleted once used, whether the request succeeds or not.

                Returns:
                    T.CreateSecretsImportSessionResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/secrets/import-sessions",
            path_params={},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.CreateSecretsImportSessionResponse, response)

    def exchange_access_token(self, body: T.ExchangeAccessTokenRequest) -> T.ExchangeAccessTokenResponse:
        """
        Exchange Access Token.

        Only for TenantUsers - Exchanges the current user access token, for an org-bound or tenant-bound token. The user must have access to the target org / tenant. The new access token expiration won't exceed the current token's one.

        Args:
            body: Request body.

        Returns:
            T.ExchangeAccessTokenResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/tokens",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.ExchangeAccessTokenResponse, response)

    def list_personal_access_tokens(self) -> T.ListPersonalAccessTokensResponse:
        """
        List Personal Access Tokens.

        Retrieve the list of your Personal Access Tokens.

        Returns:
            T.ListPersonalAccessTokensResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/auth/pats",
            path_params={},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListPersonalAccessTokensResponse, response)

    def create_personal_access_token_init(
        self, body: T.CreatePersonalAccessTokenRequest
    ) -> UserActionChallengeResponse:
        """
        Initialize Create Personal Access Token.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/pats"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def create_personal_access_token_complete(
        self, body: T.CreatePersonalAccessTokenRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.CreatePersonalAccessTokenResponse:
        """
        Complete Create Personal Access Token.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.CreatePersonalAccessTokenResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/auth/pats",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.CreatePersonalAccessTokenResponse, response)

    def get_personal_access_token(self, token_id: str) -> T.GetPersonalAccessTokenResponse:
        """
        Get Personal Access Token.

        Retrieve a specific Personal Access Token.

        Args:
            token_id: Token id.

        Returns:
            T.GetPersonalAccessTokenResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/auth/pats/{tokenId}",
            path_params={"tokenId": token_id},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetPersonalAccessTokenResponse, response)

    def update_personal_access_token_init(
        self, token_id: str, body: T.UpdatePersonalAccessTokenRequest
    ) -> UserActionChallengeResponse:
        """
        Initialize Update Personal Access Token.

        Creates a user action challenge for external signing.

        Args:
            token_id: Token id.
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/pats/{tokenId}"
        path = path.replace("{tokenId}", str(token_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def update_personal_access_token_complete(
        self, token_id: str, body: T.UpdatePersonalAccessTokenRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.UpdatePersonalAccessTokenResponse:
        """
        Complete Update Personal Access Token.

        Submits the signed challenge and makes the API request.

        Args:
            token_id: Token id.
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.UpdatePersonalAccessTokenResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/auth/pats/{tokenId}",
            path_params={"tokenId": token_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.UpdatePersonalAccessTokenResponse, response)

    def delete_personal_access_token_init(self, token_id: str) -> UserActionChallengeResponse:
        """
        Initialize Delete Personal Access Token.

        Creates a user action challenge for external signing.

        Args:
            token_id: Token id.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/pats/{tokenId}"
        path = path.replace("{tokenId}", str(token_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="DELETE",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    @deprecated("Use delete_personal_access_token_init instead.")
    def archive_personal_access_token_init(self, token_id: str) -> UserActionChallengeResponse:
        """Deprecated: use delete_personal_access_token_init instead."""
        return self.delete_personal_access_token_init(token_id=token_id)

    def delete_personal_access_token_complete(
        self, token_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.DeletePersonalAccessTokenResponse:
        """
        Complete Delete Personal Access Token.

        Submits the signed challenge and makes the API request.

        Args:
            token_id: Token id.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.DeletePersonalAccessTokenResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="DELETE",
            path="/auth/pats/{tokenId}",
            path_params={"tokenId": token_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.DeletePersonalAccessTokenResponse, response)

    @deprecated("Use delete_personal_access_token_complete instead.")
    def archive_personal_access_token_complete(
        self, token_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.DeletePersonalAccessTokenResponse:
        """Deprecated: use delete_personal_access_token_complete instead."""
        return self.delete_personal_access_token_complete(token_id=token_id, signed_challenge=signed_challenge)

    def activate_personal_access_token_init(self, token_id: str) -> UserActionChallengeResponse:
        """
        Initialize Activate Personal Access Token.

        Creates a user action challenge for external signing.

        Args:
            token_id: Token id.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/pats/{tokenId}/activate"
        path = path.replace("{tokenId}", str(token_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def activate_personal_access_token_complete(
        self, token_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.ActivatePersonalAccessTokenResponse:
        """
        Complete Activate Personal Access Token.

        Submits the signed challenge and makes the API request.

        Args:
            token_id: Token id.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.ActivatePersonalAccessTokenResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/auth/pats/{tokenId}/activate",
            path_params={"tokenId": token_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.ActivatePersonalAccessTokenResponse, response)

    def deactivate_personal_access_token_init(self, token_id: str) -> UserActionChallengeResponse:
        """
        Initialize Deactivate Personal Access Token.

        Creates a user action challenge for external signing.

        Args:
            token_id: Token id.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/pats/{tokenId}/deactivate"
        path = path.replace("{tokenId}", str(token_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def deactivate_personal_access_token_complete(
        self, token_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.DeactivatePersonalAccessTokenResponse:
        """
        Complete Deactivate Personal Access Token.

        Submits the signed challenge and makes the API request.

        Args:
            token_id: Token id.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.DeactivatePersonalAccessTokenResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/auth/pats/{tokenId}/deactivate",
            path_params={"tokenId": token_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.DeactivatePersonalAccessTokenResponse, response)

    def create_delegated_recovery_challenge_init(
        self, body: T.CreateDelegatedRecoveryChallengeRequest
    ) -> UserActionChallengeResponse:
        """
        Initialize Create Delegated Recovery Challenge.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/recover/user/delegated"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def create_delegated_recovery_challenge_complete(
        self, body: T.CreateDelegatedRecoveryChallengeRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.CreateDelegatedRecoveryChallengeResponse:
        """
        Complete Create Delegated Recovery Challenge.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.CreateDelegatedRecoveryChallengeResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/auth/recover/user/delegated",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.CreateDelegatedRecoveryChallengeResponse, response)

    def recover(self, body: T.RecoverRequest) -> T.RecoverResponse:
        """
                Recover User.

                Recovers a user, using a recovery credential. After successfully recovering the user, all of the user's previous credentials and personal access tokens will be invalidated.

        This flow requires cryptographic validation of newly created credential(s) using a recovery credential. The `recovery.credentialAssertion.clientData` field's challenge must be the _base64url-encoded_ representation of the `newCredential` object.

        The process is as follows:

        1. Construct the `newCredential` object, using the challenge obtained from either the [Create Recovery Challenge](https://docs.dfns.co/api-reference/auth/create-recovery-challenge) or [Create Delegated Recovery Challenge](https://docs.dfns.co/api-reference/auth/create-delegated-recovery-challenge) endpoints.
        2. Serialize the `newCredential` object to JSON and then base64url-encode the resulting JSON string. This _base64url-encoded_ string will serve as the challenge for the `recovery.credentialAssertion` object.
        3. Construct the `recovery.credentialAssertion` object, using the _base64url-encoded_ string generated in step 2 as its challenge.

                Args:
                    body: Request body.

                Returns:
                    T.RecoverResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/recover/user",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.RecoverResponse, response)

    @deprecated("Use recover instead.")
    def recover_user(self, body: T.RecoverRequest) -> T.RecoverResponse:
        """Deprecated: use recover instead."""
        return self.recover(body=body)

    def create_recovery_challenge(self, body: T.CreateRecoveryChallengeRequest) -> T.CreateRecoveryChallengeResponse:
        """
                Create Recovery Challenge.

                Starts a user recovery session from the recovery code received by email. It returns a challenge that will be used to verify the user's identity.

        <Note>This endpoint is for users that registered through the "Direct" registration flow. For users registered through the "Delegated" registration flow, the endpoint [Create Delegated Recovery Challenge](https://docs.dfns.co/api-reference/auth/create-delegated-recovery-challenge) should be used.</Note>

                Args:
                    body: Request body.

                Returns:
                    T.CreateRecoveryChallengeResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/recover/user/init",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.CreateRecoveryChallengeResponse, response)

    def send_recovery_code(self, body: T.SendRecoveryCodeRequest) -> T.SendRecoveryCodeResponse:
        """
              Send Recovery Code Email.

              Send the user a recovery verification code. This code is used as a second factor to verify the user initiated the recovery request.

        <Note>This endpoint is for users that registered through the "Direct" registration flow. For users registered through the "Delegated" registration flow, the endpoint [Create Delegated Recovery Challenge](https://docs.dfns.co/api-reference/auth/create-delegated-recovery-challenge) should be used.</Note>

              Args:
                  body: Request body.

              Returns:
                  T.SendRecoveryCodeResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/recover/user/code",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.SendRecoveryCodeResponse, response)

    @deprecated("Use send_recovery_code instead.")
    def send_recovery_code_email(self, body: T.SendRecoveryCodeRequest) -> T.SendRecoveryCodeResponse:
        """Deprecated: use send_recovery_code instead."""
        return self.send_recovery_code(body=body)

    def create_delegated_registration_challenge_init(
        self, body: T.CreateDelegatedRegistrationChallengeRequest
    ) -> UserActionChallengeResponse:
        """
        Initialize Create Delegated Registration Challenge.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/registration/delegated"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def create_delegated_registration_challenge_complete(
        self, body: T.CreateDelegatedRegistrationChallengeRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.CreateDelegatedRegistrationChallengeResponse:
        """
        Complete Create Delegated Registration Challenge.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.CreateDelegatedRegistrationChallengeResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/auth/registration/delegated",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.CreateDelegatedRegistrationChallengeResponse, response)

    def create_registration_challenge(
        self, body: T.CreateRegistrationChallengeRequest
    ) -> T.CreateRegistrationChallengeResponse:
        """
                Create Registration Challenge.

                Starts a user registration session from the registration code received by email. It returns a challenge that will need to be signed by a passkey and used to perform the step [Complete User Registration](/api-reference/auth/complete-user-registration). Either `orgId` or `tenantId` needs to be specified.

        <Note>
        This endpoint is for users previously created through [Create User](https://docs.dfns.co/api-reference/auth/create-user) endpoint with `registration: "Direct"`, and received a registration code by email.
        </Note>

                Args:
                    body: Request body.

                Returns:
                    T.CreateRegistrationChallengeResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/registration/init",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.CreateRegistrationChallengeResponse, response)

    def create_social_registration_challenge(
        self, body: T.CreateSocialRegistrationChallengeRequest
    ) -> T.CreateSocialRegistrationChallengeResponse:
        """
                Create Social Registration Challenge.

                Starts an end-user registration session by passing a Google ID token. It creates the end user (`EndUser`) if needed and returns a challenge that will need to be signed by a passkey and used to perform [Complete End User Registration with Wallets](/api-reference/auth/complete-end-user-registration-with-wallets).

        Only ID tokens issued by Google are accepted, and their audience must be one of the Google OAuth client IDs set in your organization's social login settings. Tokens from any other identity provider are rejected with `401` "ID Token issued by unsupported issuer". To register end users authenticated by your own identity provider, use [Create Delegated Registration Challenge](https://docs.dfns.co/api-reference/auth/create-delegated-registration-challenge).

                Args:
                    body: Request body.

                Returns:
                    T.CreateSocialRegistrationChallengeResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/registration/social",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.CreateSocialRegistrationChallengeResponse, response)

    def register(self, body: T.RegisterRequest) -> T.RegisterResponse:
        """
                Complete User Registration.

                Completes the user registration process and creates the user's initial credentials.

        All credentials submitted in this call (`firstFactorCredential`, `secondFactorCredential`, `recoveryCredential`) sign the same challenge returned by the registration init endpoint ([Create Registration Challenge](https://docs.dfns.co/api-reference/auth/create-registration-challenge), [Create Delegated Registration Challenge](https://docs.dfns.co/api-reference/auth/create-delegated-registration-challenge), or [Create Social Registration Challenge](https://docs.dfns.co/api-reference/auth/create-social-registration-challenge)).

        Always include a `recoveryCredential` for end users. Without one, a user who loses their device cannot recover access and you must initiate a delegated recovery manually. See [Implement end-user recovery](https://docs.dfns.co/guides/developers/end-user-recovery).

        The type of credentials being registered is determined by the `credentialKind` field in the nested objects (`firstFactorCredential` , `secondFactorCredential` and `recoveryCredential`). Supported credential kinds are:
        * `Fido2`: User action is signed by a user's signing device using `WebAuthn`.
        * `Key`: User action is signed by a user's, or token's, private key.
        * `PasswordProtectedKey`: User action is signed by a user's, or token's, private key. The encrypted version of the private key is stored by Dfns and returns during the signing flow for the user to decrypt it.
        * `RecoveryKey` : Similar to `PasswordProtectedKey`, but this credential can only be used to recover an account not to sign an action or login. Once this credential is used all the other user's credentials are invalidated.

                Args:
                    body: Request body.

                Returns:
                    T.RegisterResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/registration",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.RegisterResponse, response)

    @deprecated("Use register instead.")
    def complete_user_registration(self, body: T.RegisterRequest) -> T.RegisterResponse:
        """Deprecated: use register instead."""
        return self.register(body=body)

    def register_end_user(self, body: T.RegisterEndUserRequest) -> T.RegisterEndUserResponse:
        """
                Complete End User Registration with Wallets.

                Completes the end user registration process and creates the user's initial credentials along with delegated wallets for the new end user.

        All credentials submitted in this call (`firstFactorCredential`, `secondFactorCredential`, `recoveryCredential`) sign the same challenge returned by the registration init endpoint ([Create Delegated Registration Challenge](https://docs.dfns.co/api-reference/auth/create-delegated-registration-challenge) or [Create Social Registration Challenge](https://docs.dfns.co/api-reference/auth/create-social-registration-challenge)).

        Always include a `recoveryCredential` for end users. Without one, a user who loses their device cannot recover access and you must initiate a delegated recovery manually. See [Implement end-user recovery](https://docs.dfns.co/guides/developers/end-user-recovery).

        The type of credentials being registered is determined by the `credentialKind` field in the nested objects (`firstFactorCredential` , `secondFactorCredential` and `recoveryCredential`). Supported credential kinds are:
        * `Fido2`: User action is signed by a user's signing device using `WebAuthn`.
        * `Key`: User action is signed by a user's, or token's, private key.
        * `PasswordProtectedKey`: User action is signed by a user's, or token's, private key. The encrypted version of the private key is stored by Dfns and returns during the signing flow for the user to decrypt it.
        * `RecoveryKey`: Similar to `PasswordProtectedKey`, but this credential can only be used to recover an account, not to sign an action or login. Once this credential is used, all the other user's credentials are invalidated.

        The number of delegated wallets created and the wallet types are determined by the `wallets` specifications. The end user is automatically assigned `ManagedDefaultEndUserAccess` managed permission that grants the end user full access to the wallets.

                Args:
                    body: Request body.

                Returns:
                    T.RegisterEndUserResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/auth/registration/enduser",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.RegisterEndUserResponse, response)

    @deprecated("Use register_end_user instead.")
    def complete_end_user_registration_with_wallets(self, body: T.RegisterEndUserRequest) -> T.RegisterEndUserResponse:
        """Deprecated: use register_end_user instead."""
        return self.register_end_user(body=body)

    def resend_registration_code(self, body: T.ResendRegistrationCodeRequest) -> T.ResendRegistrationCodeResponse:
        """
                Resend Registration Code.

                Sends the user a new registration code. The previous registration code will be marked invalid. If the user has already completed their registration no action will be taken.

        <Note>
        This endpoint is for users previously created through [Create User](https://docs.dfns.co/api-reference/auth/create-user) endpoint with `registration: "Direct"`, and received a registration code by email.
        </Note>

                Args:
                    body: Request body.

                Returns:
                    T.ResendRegistrationCodeResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="PUT",
            path="/auth/registration/code",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.ResendRegistrationCodeResponse, response)

    def list_service_accounts(self) -> T.ListServiceAccountsResponse:
        """
        List Service Accounts.

        List all Service Accounts in your organization.

        Returns:
            T.ListServiceAccountsResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/auth/service-accounts",
            path_params={},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListServiceAccountsResponse, response)

    def create_service_account_init(self, body: T.CreateServiceAccountRequest) -> UserActionChallengeResponse:
        """
        Initialize Create Service Account.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/service-accounts"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def create_service_account_complete(
        self, body: T.CreateServiceAccountRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.CreateServiceAccountResponse:
        """
        Complete Create Service Account.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.CreateServiceAccountResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/auth/service-accounts",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.CreateServiceAccountResponse, response)

    def get_service_account(self, service_account_id: str) -> T.GetServiceAccountResponse:
        """
        Get Service Account.

        Get information about a specific Service Account.

        Args:
            service_account_id: ID of the service account.

        Returns:
            T.GetServiceAccountResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/auth/service-accounts/{serviceAccountId}",
            path_params={"serviceAccountId": service_account_id},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetServiceAccountResponse, response)

    def update_service_account_init(
        self, service_account_id: str, body: T.UpdateServiceAccountRequest
    ) -> UserActionChallengeResponse:
        """
        Initialize Update Service Account.

        Creates a user action challenge for external signing.

        Args:
            service_account_id: ID of the service account.
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/service-accounts/{serviceAccountId}"
        path = path.replace("{serviceAccountId}", str(service_account_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def update_service_account_complete(
        self,
        service_account_id: str,
        body: T.UpdateServiceAccountRequest,
        signed_challenge: SignUserActionChallengeRequest,
    ) -> T.UpdateServiceAccountResponse:
        """
        Complete Update Service Account.

        Submits the signed challenge and makes the API request.

        Args:
            service_account_id: ID of the service account.
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.UpdateServiceAccountResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/auth/service-accounts/{serviceAccountId}",
            path_params={"serviceAccountId": service_account_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.UpdateServiceAccountResponse, response)

    def delete_service_account_init(
        self, service_account_id: str, query: T.DeleteServiceAccountQuery | None = None
    ) -> UserActionChallengeResponse:
        """
        Initialize Delete Service Account.

        Creates a user action challenge for external signing.

        Args:
            service_account_id: ID of the service account.
            query: Query parameters.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/service-accounts/{serviceAccountId}"
        path = path.replace("{serviceAccountId}", str(service_account_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="DELETE",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    @deprecated("Use delete_service_account_init instead.")
    def archive_service_account_init(
        self, service_account_id: str, query: T.DeleteServiceAccountQuery | None = None
    ) -> UserActionChallengeResponse:
        """Deprecated: use delete_service_account_init instead."""
        return self.delete_service_account_init(service_account_id=service_account_id, query=query)

    def delete_service_account_complete(
        self,
        service_account_id: str,
        signed_challenge: SignUserActionChallengeRequest,
        query: T.DeleteServiceAccountQuery | None = None,
    ) -> T.DeleteServiceAccountResponse:
        """
        Complete Delete Service Account.

        Submits the signed challenge and makes the API request.

        Args:
            service_account_id: ID of the service account.
            signed_challenge: The signed challenge from external signing.
            query: Query parameters.

        Returns:
            T.DeleteServiceAccountResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="DELETE",
            path="/auth/service-accounts/{serviceAccountId}",
            path_params={"serviceAccountId": service_account_id},
            query_params=query,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.DeleteServiceAccountResponse, response)

    @deprecated("Use delete_service_account_complete instead.")
    def archive_service_account_complete(
        self,
        service_account_id: str,
        signed_challenge: SignUserActionChallengeRequest,
        query: T.DeleteServiceAccountQuery | None = None,
    ) -> T.DeleteServiceAccountResponse:
        """Deprecated: use delete_service_account_complete instead."""
        return self.delete_service_account_complete(
            service_account_id=service_account_id, signed_challenge=signed_challenge, query=query
        )

    def activate_service_account_init(self, service_account_id: str) -> UserActionChallengeResponse:
        """
        Initialize Activate Service Account.

        Creates a user action challenge for external signing.

        Args:
            service_account_id: ID of the service account.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/service-accounts/{serviceAccountId}/activate"
        path = path.replace("{serviceAccountId}", str(service_account_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def activate_service_account_complete(
        self, service_account_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.ActivateServiceAccountResponse:
        """
        Complete Activate Service Account.

        Submits the signed challenge and makes the API request.

        Args:
            service_account_id: ID of the service account.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.ActivateServiceAccountResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/auth/service-accounts/{serviceAccountId}/activate",
            path_params={"serviceAccountId": service_account_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.ActivateServiceAccountResponse, response)

    def deactivate_service_account_init(
        self, service_account_id: str, body: T.DeactivateServiceAccountRequest
    ) -> UserActionChallengeResponse:
        """
        Initialize Deactivate Service Account.

        Creates a user action challenge for external signing.

        Args:
            service_account_id: ID of the service account.
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/service-accounts/{serviceAccountId}/deactivate"
        path = path.replace("{serviceAccountId}", str(service_account_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def deactivate_service_account_complete(
        self,
        service_account_id: str,
        body: T.DeactivateServiceAccountRequest,
        signed_challenge: SignUserActionChallengeRequest,
    ) -> T.DeactivateServiceAccountResponse:
        """
        Complete Deactivate Service Account.

        Submits the signed challenge and makes the API request.

        Args:
            service_account_id: ID of the service account.
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.DeactivateServiceAccountResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/auth/service-accounts/{serviceAccountId}/deactivate",
            path_params={"serviceAccountId": service_account_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.DeactivateServiceAccountResponse, response)

    def create_service_account_credential_init(
        self, body: T.CreateServiceAccountCredentialRequest
    ) -> UserActionChallengeResponse:
        """
        Initialize Create Service Account Credential.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/service-accounts/credentials"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def create_service_account_credential_complete(
        self, body: T.CreateServiceAccountCredentialRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.CreateServiceAccountCredentialResponse:
        """
        Complete Create Service Account Credential.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.CreateServiceAccountCredentialResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/auth/service-accounts/credentials",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.CreateServiceAccountCredentialResponse, response)

    def delete_service_account_credential_init(self, credential_uuid: str) -> UserActionChallengeResponse:
        """
        Initialize Delete Service Account Credential.

        Creates a user action challenge for external signing.

        Args:
            credential_uuid: Path parameter.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/service-accounts/credentials/{credentialUuid}"
        path = path.replace("{credentialUuid}", str(credential_uuid))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="DELETE",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def delete_service_account_credential_complete(
        self, credential_uuid: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.DeleteServiceAccountCredentialResponse:
        """
        Complete Delete Service Account Credential.

        Submits the signed challenge and makes the API request.

        Args:
            credential_uuid: Path parameter.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.DeleteServiceAccountCredentialResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="DELETE",
            path="/auth/service-accounts/credentials/{credentialUuid}",
            path_params={"credentialUuid": credential_uuid},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.DeleteServiceAccountCredentialResponse, response)

    def activate_user_init(self, user_id: str) -> UserActionChallengeResponse:
        """
        Initialize Activate User.

        Creates a user action challenge for external signing.

        Args:
            user_id: User id.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/users/{userId}/activate"
        path = path.replace("{userId}", str(user_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def activate_user_complete(
        self, user_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.ActivateUserResponse:
        """
        Complete Activate User.

        Submits the signed challenge and makes the API request.

        Args:
            user_id: User id.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.ActivateUserResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/auth/users/{userId}/activate",
            path_params={"userId": user_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.ActivateUserResponse, response)

    def deactivate_user_init(self, user_id: str, body: T.DeactivateUserRequest) -> UserActionChallengeResponse:
        """
        Initialize Deactivate User.

        Creates a user action challenge for external signing.

        Args:
            user_id: User id.
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/users/{userId}/deactivate"
        path = path.replace("{userId}", str(user_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def deactivate_user_complete(
        self, user_id: str, body: T.DeactivateUserRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.DeactivateUserResponse:
        """
        Complete Deactivate User.

        Submits the signed challenge and makes the API request.

        Args:
            user_id: User id.
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.DeactivateUserResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/auth/users/{userId}/deactivate",
            path_params={"userId": user_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.DeactivateUserResponse, response)

    def get_user(self, user_id: str) -> T.GetUserResponse:
        """
        Get User.

        Retrieve information about a specific User.

        Args:
            user_id: User id.

        Returns:
            T.GetUserResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/auth/users/{userId}",
            path_params={"userId": user_id},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetUserResponse, response)

    def update_user_init(self, user_id: str, body: T.UpdateUserRequest) -> UserActionChallengeResponse:
        """
        Initialize Update User.

        Creates a user action challenge for external signing.

        Args:
            user_id: User id.
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/users/{userId}"
        path = path.replace("{userId}", str(user_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def update_user_complete(
        self, user_id: str, body: T.UpdateUserRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.UpdateUserResponse:
        """
        Complete Update User.

        Submits the signed challenge and makes the API request.

        Args:
            user_id: User id.
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.UpdateUserResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/auth/users/{userId}",
            path_params={"userId": user_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.UpdateUserResponse, response)

    def delete_user_init(self, user_id: str) -> UserActionChallengeResponse:
        """
        Initialize Delete User.

        Creates a user action challenge for external signing.

        Args:
            user_id: User id.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/users/{userId}"
        path = path.replace("{userId}", str(user_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="DELETE",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    @deprecated("Use delete_user_init instead.")
    def archive_user_init(self, user_id: str) -> UserActionChallengeResponse:
        """Deprecated: use delete_user_init instead."""
        return self.delete_user_init(user_id=user_id)

    def delete_user_complete(
        self, user_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.DeleteUserResponse:
        """
        Complete Delete User.

        Submits the signed challenge and makes the API request.

        Args:
            user_id: User id.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.DeleteUserResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="DELETE",
            path="/auth/users/{userId}",
            path_params={"userId": user_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.DeleteUserResponse, response)

    @deprecated("Use delete_user_complete instead.")
    def archive_user_complete(
        self, user_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.DeleteUserResponse:
        """Deprecated: use delete_user_complete instead."""
        return self.delete_user_complete(user_id=user_id, signed_challenge=signed_challenge)

    def list_users(self, query: T.ListUsersQuery | None = None) -> T.ListUsersResponse:
        """
        List Users.

        List all Users in your organization.

        Args:
            query: Query parameters.

        Returns:
            T.ListUsersResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/auth/users",
            path_params={},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListUsersResponse, response)

    def create_user_init(self, body: T.CreateUserRequest) -> UserActionChallengeResponse:
        """
        Initialize Create User.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/users"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def create_user_complete(
        self, body: T.CreateUserRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.CreateUserResponse:
        """
        Complete Create User.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.CreateUserResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/auth/users",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.CreateUserResponse, response)

    def invite_tenant_user_init(self, body: T.InviteTenantUserRequest) -> UserActionChallengeResponse:
        """
        Initialize Invite Tenant User.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/users/invite"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def invite_tenant_user_complete(
        self, body: T.InviteTenantUserRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.InviteTenantUserResponse:
        """
        Complete Invite Tenant User.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.InviteTenantUserResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/auth/users/invite",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.InviteTenantUserResponse, response)

    def list_user_groups(self, query: T.ListUserGroupsQuery | None = None) -> T.ListUserGroupsResponse:
        """
        List User Groups.

        List the user groups in the caller's org.

        Args:
            query: Query parameters.

        Returns:
            T.ListUserGroupsResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/auth/user-groups",
            path_params={},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListUserGroupsResponse, response)

    def create_user_group_init(self, body: T.CreateUserGroupRequest) -> UserActionChallengeResponse:
        """
        Initialize Create User Group.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/user-groups"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def create_user_group_complete(
        self, body: T.CreateUserGroupRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.CreateUserGroupResponse:
        """
        Complete Create User Group.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.CreateUserGroupResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/auth/user-groups",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.CreateUserGroupResponse, response)

    def get_user_group(self, user_group_id: str) -> T.GetUserGroupResponse:
        """
        Get User Group.

        Get a specific user group.

        Args:
            user_group_id: User group id.

        Returns:
            T.GetUserGroupResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/auth/user-groups/{userGroupId}",
            path_params={"userGroupId": user_group_id},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetUserGroupResponse, response)

    def update_user_group_init(self, user_group_id: str, body: T.UpdateUserGroupRequest) -> UserActionChallengeResponse:
        """
        Initialize Update User Group.

        Creates a user action challenge for external signing.

        Args:
            user_group_id: User group id.
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/user-groups/{userGroupId}"
        path = path.replace("{userGroupId}", str(user_group_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def update_user_group_complete(
        self, user_group_id: str, body: T.UpdateUserGroupRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.UpdateUserGroupResponse:
        """
        Complete Update User Group.

        Submits the signed challenge and makes the API request.

        Args:
            user_group_id: User group id.
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.UpdateUserGroupResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/auth/user-groups/{userGroupId}",
            path_params={"userGroupId": user_group_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.UpdateUserGroupResponse, response)

    def delete_user_group_init(self, user_group_id: str) -> UserActionChallengeResponse:
        """
        Initialize Delete User Group.

        Creates a user action challenge for external signing.

        Args:
            user_group_id: User group id.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/user-groups/{userGroupId}"
        path = path.replace("{userGroupId}", str(user_group_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="DELETE",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def delete_user_group_complete(
        self, user_group_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.DeleteUserGroupResponse:
        """
        Complete Delete User Group.

        Submits the signed challenge and makes the API request.

        Args:
            user_group_id: User group id.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.DeleteUserGroupResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="DELETE",
            path="/auth/user-groups/{userGroupId}",
            path_params={"userGroupId": user_group_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.DeleteUserGroupResponse, response)

    def list_user_group_members(
        self, user_group_id: str, query: T.ListUserGroupMembersQuery | None = None
    ) -> T.ListUserGroupMembersResponse:
        """
        List User Group Members.

        List the members of a user group.

        Args:
            user_group_id: User group id.
            query: Query parameters.

        Returns:
            T.ListUserGroupMembersResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/auth/user-groups/{userGroupId}/members",
            path_params={"userGroupId": user_group_id},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListUserGroupMembersResponse, response)

    def add_user_group_members_init(
        self, user_group_id: str, body: T.AddUserGroupMembersRequest
    ) -> UserActionChallengeResponse:
        """
        Initialize Add User Group Members.

        Creates a user action challenge for external signing.

        Args:
            user_group_id: User group id.
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/user-groups/{userGroupId}/members"
        path = path.replace("{userGroupId}", str(user_group_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def add_user_group_members_complete(
        self, user_group_id: str, body: T.AddUserGroupMembersRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.AddUserGroupMembersResponse:
        """
        Complete Add User Group Members.

        Submits the signed challenge and makes the API request.

        Args:
            user_group_id: User group id.
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.AddUserGroupMembersResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/auth/user-groups/{userGroupId}/members",
            path_params={"userGroupId": user_group_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.AddUserGroupMembersResponse, response)

    def remove_user_group_members_init(
        self, user_group_id: str, body: T.RemoveUserGroupMembersRequest
    ) -> UserActionChallengeResponse:
        """
        Initialize Remove User Group Members.

        Creates a user action challenge for external signing.

        Args:
            user_group_id: User group id.
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/auth/user-groups/{userGroupId}/members"
        path = path.replace("{userGroupId}", str(user_group_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="DELETE",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def remove_user_group_members_complete(
        self,
        user_group_id: str,
        body: T.RemoveUserGroupMembersRequest,
        signed_challenge: SignUserActionChallengeRequest,
    ) -> T.RemoveUserGroupMembersResponse:
        """
        Complete Remove User Group Members.

        Submits the signed challenge and makes the API request.

        Args:
            user_group_id: User group id.
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.RemoveUserGroupMembersResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="DELETE",
            path="/auth/user-groups/{userGroupId}/members",
            path_params={"userGroupId": user_group_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.RemoveUserGroupMembersResponse, response)
