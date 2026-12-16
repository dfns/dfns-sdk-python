"""Types for the auth domain."""

from typing import Any, Literal, TypedDict

from typing_extensions import NotRequired


class CreateUserActionSignatureRequest(TypedDict, total=False):
    """createUserActionSignature request body."""

    challengeIdentifier: str
    firstFactor: dict[str, Any]
    secondFactor: NotRequired[dict[str, Any]]


class CreateUserActionSignatureResponse(TypedDict, total=False):
    """createUserActionSignature response."""

    userAction: str


class CreateUserActionChallengeRequest(TypedDict, total=False):
    """createUserActionChallenge request body."""

    userActionServerKind: NotRequired[Literal["Api"]]
    userActionHttpMethod: Literal["POST", "PUT", "DELETE", "GET"]
    userActionHttpPath: str
    userActionPayload: str


class CreateUserActionChallengeResponse(TypedDict, total=False):
    """createUserActionChallenge response."""

    challenge: str
    challengeIdentifier: str
    supportedCredentialKinds: list[dict[str, Any]]
    userVerification: Literal["required", "preferred", "discouraged"]
    attestation: Literal["none", "indirect", "direct", "enterprise"]
    allowCredentials: dict[str, Any]
    externalAuthenticationUrl: str


class ListAuditLogsQuery(TypedDict, total=False):
    """listAuditLogs query parameters."""

    startTime: str
    endTime: str
    userId: NotRequired[str]


class GetAuditLogResponse(TypedDict, total=False):
    """getAuditLog response."""

    id: str
    action: str
    payloadRedacted: bool
    actionToken: str
    userId: Any
    username: Any
    datePerformed: str
    dateSigned: str
    dateResolved: str
    responseStatus: Any
    responseError: Any
    firstFactorCredential: dict[str, Any]


class ListCredentialsResponse(TypedDict, total=False):
    """listCredentials response."""

    items: list[dict[str, Any]]


class CreateCredentialResponse(TypedDict, total=False):
    """createCredential response."""

    kind: Literal["Fido2", "Key", "PasswordProtectedKey", "RecoveryKey", "SessionKey"]
    credentialId: str
    credentialUuid: str
    dateCreated: str
    isActive: bool
    name: str
    publicKey: str
    relyingPartyId: str
    origin: str


class CreateCredentialChallengeRequest(TypedDict, total=False):
    """createCredentialChallenge request body."""

    kind: Literal["Fido2", "Key", "PasswordProtectedKey", "RecoveryKey"]


class ActivateCredentialRequest(TypedDict, total=False):
    """activateCredential request body."""

    credentialUuid: str


class ActivateCredentialResponse(TypedDict, total=False):
    """activateCredential response."""

    message: str


class DeleteCredentialResponse(TypedDict, total=False):
    """deleteCredential response."""

    pass


class DeactivateCredentialRequest(TypedDict, total=False):
    """deactivateCredential request body."""

    credentialUuid: str


class DeactivateCredentialResponse(TypedDict, total=False):
    """deactivateCredential response."""

    message: str


class CreateCredentialCodeRequest(TypedDict, total=False):
    """createCredentialCode request body."""

    expiration: str | int


class CreateCredentialCodeResponse(TypedDict, total=False):
    """createCredentialCode response."""

    code: str
    expiration: str


class CreateCredentialChallengeWithCodeRequest(TypedDict, total=False):
    """createCredentialChallengeWithCode request body."""

    credentialKind: Literal["Fido2", "Key", "PasswordProtectedKey", "RecoveryKey"]
    code: str


class CreateCredentialWithCodeResponse(TypedDict, total=False):
    """createCredentialWithCode response."""

    kind: Literal["Fido2", "Key", "PasswordProtectedKey", "RecoveryKey", "SessionKey"]
    credentialId: str
    credentialUuid: str
    dateCreated: str
    isActive: bool
    name: str
    publicKey: str
    relyingPartyId: str
    origin: str


class ReleasePasswordProtectedKeyRequest(TypedDict, total=False):
    """releasePasswordProtectedKey request body."""

    challengeIdentifier: str
    proofs: list[dict[str, Any]]


class ReleasePasswordProtectedKeyResponse(TypedDict, total=False):
    """releasePasswordProtectedKey response."""

    credId: str
    encryptedPrivateKey: str


class CreateLoginChallengeRequest(TypedDict, total=False):
    """createLoginChallenge request body."""

    username: NotRequired[str]
    orgId: NotRequired[str]
    tenantId: NotRequired[str]
    loginCode: NotRequired[str]


class CreateLoginChallengeResponse(TypedDict, total=False):
    """createLoginChallenge response."""

    challenge: str
    challengeIdentifier: str
    supportedCredentialKinds: list[dict[str, Any]]
    userVerification: Literal["required", "preferred", "discouraged"]
    attestation: Literal["none", "indirect", "direct", "enterprise"]
    allowCredentials: dict[str, Any]
    externalAuthenticationUrl: str


class DelegatedLoginRequest(TypedDict, total=False):
    """delegatedLogin request body."""

    username: str


class DelegatedLoginResponse(TypedDict, total=False):
    """delegatedLogin response."""

    token: str
    expiry: NotRequired[float]
    identity: NotRequired[dict[str, Any]]


class LoginRequest(TypedDict, total=False):
    """login request body."""

    challengeIdentifier: str
    firstFactor: dict[str, Any]
    secondFactor: NotRequired[dict[str, Any]]


class LogoutRequest(TypedDict, total=False):
    """logout request body."""

    allSessions: NotRequired[bool]


class LogoutResponse(TypedDict, total=False):
    """logout response."""

    message: str


class OidcLoginCredentialsResponse(TypedDict, total=False):
    """oidcLoginCredentials response."""

    kind: Literal["Fido2", "Key", "PasswordProtectedKey", "RecoveryKey", "SessionKey"]
    credentialId: str
    credentialUuid: str
    dateCreated: str
    isActive: bool
    name: str
    publicKey: str
    relyingPartyId: str
    origin: str


class OidcLoginRequest(TypedDict, total=False):
    """oidcLogin request body."""

    code: str
    state: str


class OidcLoginResponse(TypedDict, total=False):
    """oidcLogin response."""

    token: str
    expiry: NotRequired[float]
    identity: NotRequired[dict[str, Any]]
    credentialChallenge: NotRequired[dict[str, Any]]


class OidcLoginInitRequest(TypedDict, total=False):
    """oidcLoginInit request body."""

    orgId: NotRequired[str]
    tenantId: NotRequired[str]
    redirectUri: str
    nonce: NotRequired[str]


class OidcLoginInitResponse(TypedDict, total=False):
    """oidcLoginInit response."""

    redirectUrl: str


class SendLoginCodeRequest(TypedDict, total=False):
    """sendLoginCode request body."""

    username: str
    orgId: NotRequired[str]
    tenantId: NotRequired[str]


class SendLoginCodeResponse(TypedDict, total=False):
    """sendLoginCode response."""

    message: str


class SocialLoginRequest(TypedDict, total=False):
    """socialLogin request body."""

    orgId: NotRequired[str]
    socialLoginProviderKind: Literal["Oidc"]
    idToken: str


class SocialLoginResponse(TypedDict, total=False):
    """socialLogin response."""

    token: str
    expiry: NotRequired[float]
    identity: NotRequired[dict[str, Any]]


class SsoLoginRequest(TypedDict, total=False):
    """ssoLogin request body."""

    code: str
    state: str


class SsoLoginResponse(TypedDict, total=False):
    """ssoLogin response."""

    token: str
    expiry: NotRequired[float]
    identity: NotRequired[dict[str, Any]]


class SsoLoginInitRequest(TypedDict, total=False):
    """ssoLoginInit request body."""

    orgId: NotRequired[str]
    tenantId: NotRequired[str]
    clientId: str
    redirectUri: str


class SsoLoginInitResponse(TypedDict, total=False):
    """ssoLoginInit response."""

    ssoRedirectUrl: str


class CreateSecretsImportSessionResponse(TypedDict, total=False):
    """createSecretsImportSession response."""

    publicKey: str
    protectedHeader: dict[str, Any]


class ExchangeAccessTokenRequest(TypedDict, total=False):
    """exchangeAccessToken request body."""

    target: str


class ExchangeAccessTokenResponse(TypedDict, total=False):
    """exchangeAccessToken response."""

    token: str


class ListPersonalAccessTokensResponse(TypedDict, total=False):
    """listPersonalAccessTokens response."""

    items: list[dict[str, Any]]


class CreatePersonalAccessTokenRequest(TypedDict, total=False):
    """createPersonalAccessToken request body."""

    name: str
    publicKey: str
    permissionId: NotRequired[str]
    externalId: NotRequired[str]
    daysValid: NotRequired[int]
    secondsValid: NotRequired[int]


class CreatePersonalAccessTokenResponse(TypedDict, total=False):
    """createPersonalAccessToken response."""

    accessToken: str
    dateCreated: str
    dateExpires: NotRequired[str]
    credId: str
    isActive: bool
    kind: Literal["Pat", "ServiceAccount", "Token", "Code", "Recovery", "Temp"]
    linkedUserId: str
    name: str
    orgId: str
    publicKey: str
    tokenId: str
    permissionAssignments: list[dict[str, Any]]


class GetPersonalAccessTokenResponse(TypedDict, total=False):
    """getPersonalAccessToken response."""

    accessToken: NotRequired[str]
    dateCreated: str
    dateExpires: NotRequired[str]
    credId: str
    isActive: bool
    kind: Literal["Pat", "ServiceAccount", "Token", "Code", "Recovery", "Temp"]
    linkedUserId: str
    name: str
    orgId: str
    permissionAssignments: list[dict[str, Any]]
    publicKey: str
    tokenId: str


class UpdatePersonalAccessTokenRequest(TypedDict, total=False):
    """updatePersonalAccessToken request body."""

    name: NotRequired[str]
    externalId: NotRequired[str]


class UpdatePersonalAccessTokenResponse(TypedDict, total=False):
    """updatePersonalAccessToken response."""

    accessToken: NotRequired[str]
    dateCreated: str
    dateExpires: NotRequired[str]
    credId: str
    isActive: bool
    kind: Literal["Pat", "ServiceAccount", "Token", "Code", "Recovery", "Temp"]
    linkedUserId: str
    name: str
    orgId: str
    permissionAssignments: list[dict[str, Any]]
    publicKey: str
    tokenId: str


class DeletePersonalAccessTokenResponse(TypedDict, total=False):
    """deletePersonalAccessToken response."""

    accessToken: NotRequired[str]
    dateCreated: str
    dateExpires: NotRequired[str]
    credId: str
    isActive: bool
    kind: Literal["Pat", "ServiceAccount", "Token", "Code", "Recovery", "Temp"]
    linkedUserId: str
    name: str
    orgId: str
    permissionAssignments: list[dict[str, Any]]
    publicKey: str
    tokenId: str


class ActivatePersonalAccessTokenResponse(TypedDict, total=False):
    """activatePersonalAccessToken response."""

    accessToken: NotRequired[str]
    dateCreated: str
    dateExpires: NotRequired[str]
    credId: str
    isActive: bool
    kind: Literal["Pat", "ServiceAccount", "Token", "Code", "Recovery", "Temp"]
    linkedUserId: str
    name: str
    orgId: str
    permissionAssignments: list[dict[str, Any]]
    publicKey: str
    tokenId: str


class DeactivatePersonalAccessTokenResponse(TypedDict, total=False):
    """deactivatePersonalAccessToken response."""

    accessToken: NotRequired[str]
    dateCreated: str
    dateExpires: NotRequired[str]
    credId: str
    isActive: bool
    kind: Literal["Pat", "ServiceAccount", "Token", "Code", "Recovery", "Temp"]
    linkedUserId: str
    name: str
    orgId: str
    permissionAssignments: list[dict[str, Any]]
    publicKey: str
    tokenId: str


class CreateDelegatedRecoveryChallengeRequest(TypedDict, total=False):
    """createDelegatedRecoveryChallenge request body."""

    username: str
    credentialId: str


class CreateDelegatedRecoveryChallengeResponse(TypedDict, total=False):
    """createDelegatedRecoveryChallenge response."""

    user: dict[str, Any]
    temporaryAuthenticationToken: str
    challenge: str
    supportedCredentialKinds: dict[str, Any]
    authenticatorSelection: dict[str, Any]
    attestation: Literal["none", "indirect", "direct", "enterprise"]
    pubKeyCredParams: list[dict[str, Any]]
    excludeCredentials: list[dict[str, Any]]
    otpUrl: str
    allowedRecoveryCredentials: list[dict[str, Any]]


class RecoverRequest(TypedDict, total=False):
    """recover request body."""

    recovery: dict[str, Any]
    newCredentials: dict[str, Any]


class RecoverResponse(TypedDict, total=False):
    """recover response."""

    credential: dict[str, Any]
    user: dict[str, Any]


class CreateRecoveryChallengeRequest(TypedDict, total=False):
    """createRecoveryChallenge request body."""

    username: str
    verificationCode: str
    orgId: NotRequired[str]
    tenantId: NotRequired[str]
    credentialId: str


class CreateRecoveryChallengeResponse(TypedDict, total=False):
    """createRecoveryChallenge response."""

    user: dict[str, Any]
    temporaryAuthenticationToken: str
    challenge: str
    supportedCredentialKinds: dict[str, Any]
    authenticatorSelection: dict[str, Any]
    attestation: Literal["none", "indirect", "direct", "enterprise"]
    pubKeyCredParams: list[dict[str, Any]]
    excludeCredentials: list[dict[str, Any]]
    otpUrl: str
    allowedRecoveryCredentials: list[dict[str, Any]]


class SendRecoveryCodeRequest(TypedDict, total=False):
    """sendRecoveryCode request body."""

    username: str
    orgId: NotRequired[str]
    tenantId: NotRequired[str]


class SendRecoveryCodeResponse(TypedDict, total=False):
    """sendRecoveryCode response."""

    message: str


class CreateDelegatedRegistrationChallengeRequest(TypedDict, total=False):
    """createDelegatedRegistrationChallenge request body."""

    email: str
    kind: Literal["CustomerEmployee", "EndUser"]
    externalId: NotRequired[str]


class CreateDelegatedRegistrationChallengeResponse(TypedDict, total=False):
    """createDelegatedRegistrationChallenge response."""

    user: dict[str, Any]
    temporaryAuthenticationToken: str
    challenge: str
    supportedCredentialKinds: dict[str, Any]
    authenticatorSelection: dict[str, Any]
    attestation: Literal["none", "indirect", "direct", "enterprise"]
    pubKeyCredParams: list[dict[str, Any]]
    excludeCredentials: list[dict[str, Any]]
    otpUrl: str


class CreateRegistrationChallengeRequest(TypedDict, total=False):
    """createRegistrationChallenge request body."""

    orgId: NotRequired[str]
    tenantId: NotRequired[str]
    username: str
    registrationCode: str


class CreateRegistrationChallengeResponse(TypedDict, total=False):
    """createRegistrationChallenge response."""

    user: dict[str, Any]
    temporaryAuthenticationToken: str
    challenge: str
    supportedCredentialKinds: dict[str, Any]
    authenticatorSelection: dict[str, Any]
    attestation: Literal["none", "indirect", "direct", "enterprise"]
    pubKeyCredParams: list[dict[str, Any]]
    excludeCredentials: list[dict[str, Any]]
    otpUrl: str


class CreateSocialRegistrationChallengeRequest(TypedDict, total=False):
    """createSocialRegistrationChallenge request body."""

    orgId: NotRequired[str]
    socialLoginProviderKind: Literal["Oidc"]
    idToken: str


class CreateSocialRegistrationChallengeResponse(TypedDict, total=False):
    """createSocialRegistrationChallenge response."""

    user: dict[str, Any]
    temporaryAuthenticationToken: str
    challenge: str
    supportedCredentialKinds: dict[str, Any]
    authenticatorSelection: dict[str, Any]
    attestation: Literal["none", "indirect", "direct", "enterprise"]
    pubKeyCredParams: list[dict[str, Any]]
    excludeCredentials: list[dict[str, Any]]
    otpUrl: str


class RegisterRequest(TypedDict, total=False):
    """register request body."""

    firstFactorCredential: dict[str, Any]
    secondFactorCredential: NotRequired[dict[str, Any]]
    recoveryCredential: NotRequired[dict[str, Any]]


class RegisterResponse(TypedDict, total=False):
    """register response."""

    credential: dict[str, Any]
    user: dict[str, Any]


class RegisterEndUserRequest(TypedDict, total=False):
    """registerEndUser request body."""

    firstFactorCredential: dict[str, Any]
    secondFactorCredential: NotRequired[dict[str, Any]]
    recoveryCredential: NotRequired[dict[str, Any]]
    wallets: list[dict[str, Any]]


class RegisterEndUserResponse(TypedDict, total=False):
    """registerEndUser response."""

    credential: dict[str, Any]
    user: dict[str, Any]
    authentication: dict[str, Any]
    wallets: list[dict[str, Any]]


class ResendRegistrationCodeRequest(TypedDict, total=False):
    """resendRegistrationCode request body."""

    username: str
    orgId: NotRequired[str]
    tenantId: NotRequired[str]


class ResendRegistrationCodeResponse(TypedDict, total=False):
    """resendRegistrationCode response."""

    message: str


class ListServiceAccountsResponse(TypedDict, total=False):
    """listServiceAccounts response."""

    items: list[dict[str, Any]]


class CreateServiceAccountRequest(TypedDict, total=False):
    """createServiceAccount request body."""

    name: str
    publicKey: str
    permissionId: NotRequired[str]
    externalId: NotRequired[str]
    daysValid: NotRequired[int]
    federatedIdentity: NotRequired[dict[str, Any]]


class CreateServiceAccountResponse(TypedDict, total=False):
    """createServiceAccount response."""

    userInfo: dict[str, Any]
    accessTokens: list[dict[str, Any]]


class GetServiceAccountResponse(TypedDict, total=False):
    """getServiceAccount response."""

    userInfo: dict[str, Any]
    accessTokens: list[dict[str, Any]]


class UpdateServiceAccountRequest(TypedDict, total=False):
    """updateServiceAccount request body."""

    name: NotRequired[str]
    externalId: NotRequired[str]


class UpdateServiceAccountResponse(TypedDict, total=False):
    """updateServiceAccount response."""

    userInfo: dict[str, Any]
    accessTokens: list[dict[str, Any]]


class DeleteServiceAccountResponse(TypedDict, total=False):
    """deleteServiceAccount response."""

    userInfo: dict[str, Any]
    accessTokens: list[dict[str, Any]]


class DeleteServiceAccountQuery(TypedDict, total=False):
    """deleteServiceAccount query parameters."""

    force: NotRequired[Any]


class ActivateServiceAccountResponse(TypedDict, total=False):
    """activateServiceAccount response."""

    userInfo: dict[str, Any]
    accessTokens: list[dict[str, Any]]


class DeactivateServiceAccountRequest(TypedDict, total=False):
    """deactivateServiceAccount request body."""

    force: NotRequired[bool]


class DeactivateServiceAccountResponse(TypedDict, total=False):
    """deactivateServiceAccount response."""

    userInfo: dict[str, Any]
    accessTokens: list[dict[str, Any]]


class CreateServiceAccountCredentialRequest(TypedDict, total=False):
    """createServiceAccountCredential request body."""

    publicKey: str
    name: NotRequired[str]


class CreateServiceAccountCredentialResponse(TypedDict, total=False):
    """createServiceAccountCredential response."""

    kind: Literal["Fido2", "Key", "PasswordProtectedKey", "RecoveryKey", "SessionKey"]
    credentialId: str
    credentialUuid: str
    dateCreated: str
    isActive: bool
    name: str
    publicKey: str
    relyingPartyId: str
    origin: str


class DeleteServiceAccountCredentialResponse(TypedDict, total=False):
    """deleteServiceAccountCredential response."""

    pass


class ActivateUserResponse(TypedDict, total=False):
    """activateUser response."""

    username: str
    name: str
    userId: str
    kind: Literal["TenantUser", "CustomerEmployee", "EndUser"]
    credentialUuid: str
    credentialId: NotRequired[str]
    orgId: NotRequired[str]
    tenantId: NotRequired[str]
    permissions: NotRequired[list[str]]
    isActive: bool
    isServiceAccount: bool
    isRegistered: bool
    isSSORequired: bool
    permissionAssignments: list[dict[str, Any]]


class DeactivateUserRequest(TypedDict, total=False):
    """deactivateUser request body."""

    force: NotRequired[bool]


class DeactivateUserResponse(TypedDict, total=False):
    """deactivateUser response."""

    username: str
    name: str
    userId: str
    kind: Literal["TenantUser", "CustomerEmployee", "EndUser"]
    credentialUuid: str
    credentialId: NotRequired[str]
    orgId: NotRequired[str]
    tenantId: NotRequired[str]
    permissions: NotRequired[list[str]]
    isActive: bool
    isServiceAccount: bool
    isRegistered: bool
    isSSORequired: bool
    permissionAssignments: list[dict[str, Any]]


class GetUserResponse(TypedDict, total=False):
    """getUser response."""

    username: str
    name: str
    userId: str
    kind: Literal["TenantUser", "CustomerEmployee", "EndUser"]
    credentialUuid: str
    credentialId: NotRequired[str]
    orgId: NotRequired[str]
    tenantId: NotRequired[str]
    permissions: NotRequired[list[str]]
    isActive: bool
    isServiceAccount: bool
    isRegistered: bool
    isSSORequired: bool
    permissionAssignments: list[dict[str, Any]]


class UpdateUserRequest(TypedDict, total=False):
    """updateUser request body."""

    isSSORequired: bool


class UpdateUserResponse(TypedDict, total=False):
    """updateUser response."""

    username: str
    name: str
    userId: str
    kind: Literal["TenantUser", "CustomerEmployee", "EndUser"]
    credentialUuid: str
    credentialId: NotRequired[str]
    orgId: NotRequired[str]
    tenantId: NotRequired[str]
    permissions: NotRequired[list[str]]
    isActive: bool
    isServiceAccount: bool
    isRegistered: bool
    isSSORequired: bool
    permissionAssignments: list[dict[str, Any]]


class DeleteUserResponse(TypedDict, total=False):
    """deleteUser response."""

    username: str
    name: str
    userId: str
    kind: Literal["TenantUser", "CustomerEmployee", "EndUser"]
    credentialUuid: str
    credentialId: NotRequired[str]
    orgId: NotRequired[str]
    tenantId: NotRequired[str]
    permissions: NotRequired[list[str]]
    isActive: bool
    isServiceAccount: bool
    isRegistered: bool
    isSSORequired: bool
    permissionAssignments: list[dict[str, Any]]


class ListUsersResponse(TypedDict, total=False):
    """listUsers response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListUsersQuery(TypedDict, total=False):
    """listUsers query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]
    kind: NotRequired[
        Literal["TenantUser", "CustomerEmployee", "EndUser"]
        | list[Literal["TenantUser", "CustomerEmployee", "EndUser"]]
    ]


class CreateUserRequest(TypedDict, total=False):
    """createUser request body."""

    email: str
    kind: Literal["CustomerEmployee", "EndUser"]
    externalId: NotRequired[str]
    isSSORequired: NotRequired[bool]
    registration: NotRequired[Literal["Direct", "Delegated"]]


class CreateUserResponse(TypedDict, total=False):
    """createUser response."""

    username: str
    name: str
    userId: str
    kind: Literal["TenantUser", "CustomerEmployee", "EndUser"]
    credentialUuid: str
    credentialId: NotRequired[str]
    orgId: NotRequired[str]
    tenantId: NotRequired[str]
    permissions: NotRequired[list[str]]
    isActive: bool
    isServiceAccount: bool
    isRegistered: bool
    isSSORequired: bool
    permissionAssignments: list[dict[str, Any]]


class InviteTenantUserRequest(TypedDict, total=False):
    """inviteTenantUser request body."""

    email: str
    kind: Literal["TenantUser"]


class InviteTenantUserResponse(TypedDict, total=False):
    """inviteTenantUser response."""

    pass


class ListUserGroupsResponse(TypedDict, total=False):
    """listUserGroups response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListUserGroupsQuery(TypedDict, total=False):
    """listUserGroups query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]


class CreateUserGroupRequest(TypedDict, total=False):
    """createUserGroup request body."""

    name: str
    description: NotRequired[str]


class CreateUserGroupResponse(TypedDict, total=False):
    """createUserGroup response."""

    id: str
    orgId: NotRequired[str]
    tenantId: NotRequired[str]
    name: str
    description: NotRequired[str]
    memberCount: int
    dateCreated: str
    dateUpdated: str


class GetUserGroupResponse(TypedDict, total=False):
    """getUserGroup response."""

    id: str
    orgId: NotRequired[str]
    tenantId: NotRequired[str]
    name: str
    description: NotRequired[str]
    memberCount: int
    dateCreated: str
    dateUpdated: str


class UpdateUserGroupRequest(TypedDict, total=False):
    """updateUserGroup request body."""

    name: NotRequired[str]
    description: NotRequired[Any]


class UpdateUserGroupResponse(TypedDict, total=False):
    """updateUserGroup response."""

    id: str
    orgId: NotRequired[str]
    tenantId: NotRequired[str]
    name: str
    description: NotRequired[str]
    memberCount: int
    dateCreated: str
    dateUpdated: str


class DeleteUserGroupResponse(TypedDict, total=False):
    """deleteUserGroup response."""

    pass


class ListUserGroupMembersResponse(TypedDict, total=False):
    """listUserGroupMembers response."""

    items: list[dict[str, Any]]
    nextPageToken: NotRequired[str]


class ListUserGroupMembersQuery(TypedDict, total=False):
    """listUserGroupMembers query parameters."""

    limit: NotRequired[int]
    paginationToken: NotRequired[str]


class AddUserGroupMembersRequest(TypedDict, total=False):
    """addUserGroupMembers request body."""

    userIds: list[str]


class AddUserGroupMembersResponse(TypedDict, total=False):
    """addUserGroupMembers response."""

    pass


class RemoveUserGroupMembersRequest(TypedDict, total=False):
    """removeUserGroupMembers request body."""

    userIds: list[str]


class RemoveUserGroupMembersResponse(TypedDict, total=False):
    """removeUserGroupMembers response."""

    pass


# Deprecated: use DeleteCredentialResponse instead.
ArchiveCredentialResponse = DeleteCredentialResponse

# Deprecated: use LoginRequest instead.
CompleteUserLoginRequest = LoginRequest

# Deprecated: use OidcLoginRequest instead.
CompleteOidcLoginRequest = OidcLoginRequest

# Deprecated: use OidcLoginResponse instead.
CompleteOidcLoginResponse = OidcLoginResponse

# Deprecated: use OidcLoginInitRequest instead.
InitiateOidcLoginRequest = OidcLoginInitRequest

# Deprecated: use OidcLoginInitResponse instead.
InitiateOidcLoginResponse = OidcLoginInitResponse

# Deprecated: use SsoLoginRequest instead.
CompleteSsoLoginRequest = SsoLoginRequest

# Deprecated: use SsoLoginResponse instead.
CompleteSsoLoginResponse = SsoLoginResponse

# Deprecated: use SsoLoginInitRequest instead.
InitiateSsoLoginRequest = SsoLoginInitRequest

# Deprecated: use SsoLoginInitResponse instead.
InitiateSsoLoginResponse = SsoLoginInitResponse

# Deprecated: use DeletePersonalAccessTokenResponse instead.
ArchivePersonalAccessTokenResponse = DeletePersonalAccessTokenResponse

# Deprecated: use RecoverRequest instead.
RecoverUserRequest = RecoverRequest

# Deprecated: use RecoverResponse instead.
RecoverUserResponse = RecoverResponse

# Deprecated: use SendRecoveryCodeRequest instead.
SendRecoveryCodeEmailRequest = SendRecoveryCodeRequest

# Deprecated: use SendRecoveryCodeResponse instead.
SendRecoveryCodeEmailResponse = SendRecoveryCodeResponse

# Deprecated: use RegisterRequest instead.
CompleteUserRegistrationRequest = RegisterRequest

# Deprecated: use RegisterResponse instead.
CompleteUserRegistrationResponse = RegisterResponse

# Deprecated: use RegisterEndUserRequest instead.
CompleteEndUserRegistrationWithWalletsRequest = RegisterEndUserRequest

# Deprecated: use RegisterEndUserResponse instead.
CompleteEndUserRegistrationWithWalletsResponse = RegisterEndUserResponse

# Deprecated: use DeleteServiceAccountResponse instead.
ArchiveServiceAccountResponse = DeleteServiceAccountResponse

# Deprecated: use DeleteServiceAccountQuery instead.
ArchiveServiceAccountQuery = DeleteServiceAccountQuery

# Deprecated: use DeleteUserResponse instead.
ArchiveUserResponse = DeleteUserResponse
