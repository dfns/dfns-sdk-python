"""Delegated client for the wallets domain."""

import json
from typing import Any, cast

from typing_extensions import deprecated

from ..._internal import HttpClient
from ...base_auth_api import BaseAuthApi, SignUserActionChallengeRequest, UserActionChallengeResponse
from . import types as T


class DelegatedWalletsClient:
    """
    Delegated client for wallets operations.

    This client separates user action signing into _init() and _complete() method pairs,
    allowing external systems to handle the signing process.
    """

    def __init__(self, http_client: HttpClient):
        self._http = http_client

    def abort_transaction_init(self, wallet_id: str, transaction_id: str) -> UserActionChallengeResponse:
        """
        Initialize Abort Transaction.

        Creates a user action challenge for external signing.

        Args:
            wallet_id: Wallet id.
            transaction_id: Transaction id.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/{walletId}/transactions/{transactionId}/abort"
        path = path.replace("{walletId}", str(wallet_id))
        path = path.replace("{transactionId}", str(transaction_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def abort_transaction_complete(
        self, wallet_id: str, transaction_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.AbortTransactionResponse:
        """
        Complete Abort Transaction.

        Submits the signed challenge and makes the API request.

        Args:
            wallet_id: Wallet id.
            transaction_id: Transaction id.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.AbortTransactionResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/wallets/{walletId}/transactions/{transactionId}/abort",
            path_params={"walletId": wallet_id, "transactionId": transaction_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.AbortTransactionResponse, response)

    def abort_transfer_init(self, wallet_id: str, transfer_id: str) -> UserActionChallengeResponse:
        """
        Initialize Abort Transfer.

        Creates a user action challenge for external signing.

        Args:
            wallet_id: Wallet id.
            transfer_id: Transfer id.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/{walletId}/transfers/{transferId}/abort"
        path = path.replace("{walletId}", str(wallet_id))
        path = path.replace("{transferId}", str(transfer_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def abort_transfer_complete(
        self, wallet_id: str, transfer_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.AbortTransferResponse:
        """
        Complete Abort Transfer.

        Submits the signed challenge and makes the API request.

        Args:
            wallet_id: Wallet id.
            transfer_id: Transfer id.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.AbortTransferResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/wallets/{walletId}/transfers/{transferId}/abort",
            path_params={"walletId": wallet_id, "transferId": transfer_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.AbortTransferResponse, response)

    def activate_wallet_init(self, wallet_id: str, body: dict[str, Any]) -> UserActionChallengeResponse:
        """
        Initialize Activate Wallet.

        Creates a user action challenge for external signing.

        Args:
            wallet_id: Wallet id.
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/{walletId}/activate"
        path = path.replace("{walletId}", str(wallet_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def activate_wallet_complete(
        self, wallet_id: str, body: dict[str, Any], signed_challenge: SignUserActionChallengeRequest
    ) -> T.ActivateWalletResponse:
        """
        Complete Activate Wallet.

        Submits the signed challenge and makes the API request.

        Args:
            wallet_id: Wallet id.
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.ActivateWalletResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/wallets/{walletId}/activate",
            path_params={"walletId": wallet_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.ActivateWalletResponse, response)

    def batch_get_wallet_assets(self, body: T.BatchGetWalletAssetsRequest) -> T.BatchGetWalletAssetsResponse:
        """
                Batch Get Wallet Assets.

                Returns the stored balances of your organization's wallets: the wallets you name in `walletIds`, up to 1,000 a call, or without `walletIds` every active wallet, page by page.

        **Items.** An item carries the wallet's `walletId`, `network` and `assets`, in the order of `walletIds`, or oldest wallet first without it. Wallets that belong to a vault are included. An id is left out when no wallet of your organization has it, when the wallet is archived, or when the wallet was created in the last few seconds, so match items by `walletId`, never by position.

        **Assets.** By default a wallet returns its native asset and its verified tokens with a nonzero balance; `assets: 'native'` returns the native asset only, and `assets: 'all'` the native asset and every token with a nonzero balance, verified or not. Unverified tokens include imitations of real ones, such as a USDC on another contract, so tell tokens apart by `network` and `tid`, never by symbol; the balance of a confidential token can be its encrypted value rather than a number. `tokens` returns only the listed tokens instead, verified or not, zero balances included. Each asset carries its `tid` and the `blockNumber` of the last change Dfns recorded to its balance.

        **How current.** On networks Dfns indexes, Dfns records every balance change as it processes the chain, so a balance is current up to the delay of that processing, even when its `blockNumber` is old: it is the block of the last change, not of the last check. On networks Dfns does not index, the stored native balance changes only when [Get Wallet Assets](https://docs.dfns.co/api-reference/wallets/get-wallet-assets) reads the wallet, which refreshes it from the chain.

        **Pages.** A page returns at most 25,000 assets, and without `walletIds` at most 1,000 wallets, and never splits a wallet. When more wallets remain, the response carries a `nextPageToken`: send it as `paginationToken`, with the rest of the request unchanged, to get the next wallets. A `tokens` read of named wallets fits one page. A single wallet holding more than 25,000 assets fails with a 422; read its tokens with `tokens`.

        **Totals.** `includeTotals` adds `totals`, the assets of the page summed per network and token, in base units.

        Requires the `Wallets:Read` permission. Not available to end users of delegated wallets, because it reads wallets across the organization.

                Args:
                    body: Request body.

                Returns:
                    T.BatchGetWalletAssetsResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/wallets/assets/batch-get",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.BatchGetWalletAssetsResponse, response)

    def list_bulk_wallet_jobs(self, query: T.ListBulkWalletJobsQuery | None = None) -> T.ListBulkWalletJobsResponse:
        """
        List Bulk Wallet Jobs.

        List the org bulk wallet creation jobs, most recent first, with progress and status.

        Args:
            query: Query parameters.

        Returns:
            T.ListBulkWalletJobsResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/wallets/bulk-create",
            path_params={},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListBulkWalletJobsResponse, response)

    def bulk_create_wallets_init(self, body: T.BulkCreateWalletsRequest) -> UserActionChallengeResponse:
        """
        Initialize Bulk Create Wallets.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/bulk-create"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def bulk_create_wallets_complete(
        self, body: T.BulkCreateWalletsRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.BulkCreateWalletsResponse:
        """
        Complete Bulk Create Wallets.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.BulkCreateWalletsResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/wallets/bulk-create",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.BulkCreateWalletsResponse, response)

    def get_bulk_wallet_job(self, job_id: str) -> T.GetBulkWalletJobResponse:
        """
        Get Bulk Wallet Job.

        Retrieve a single bulk wallet creation job by its ID, with progress and status.

        Args:
            job_id: The bulk wallet creation job to retrieve.

        Returns:
            T.GetBulkWalletJobResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/wallets/bulk-create/{jobId}",
            path_params={"jobId": job_id},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetBulkWalletJobResponse, response)

    def list_bulk_wallet_job_wallets(
        self, job_id: str, query: T.ListBulkWalletJobWalletsQuery | None = None
    ) -> T.ListBulkWalletJobWalletsResponse:
        """
        List Bulk Wallet Job Wallets.

        List every wallet created by a bulk wallet creation job, ordered by wallet ID and paginated. Only available once the job has completed.

        Args:
            job_id: The bulk wallet creation job whose wallets to list.
            query: Query parameters.

        Returns:
            T.ListBulkWalletJobWalletsResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/wallets/bulk-create/{jobId}/wallets",
            path_params={"jobId": job_id},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListBulkWalletJobWalletsResponse, response)

    def list_transactions(
        self, wallet_id: str, query: T.ListTransactionsQuery | None = None
    ) -> T.ListTransactionsResponse:
        """
        List Transactions.

        Retrieves a list of transactions requests for the specified wallet.

        Args:
            wallet_id: Wallet id.
            query: Query parameters.

        Returns:
            T.ListTransactionsResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/wallets/{walletId}/transactions",
            path_params={"walletId": wallet_id},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListTransactionsResponse, response)

    def sign_and_broadcast_transaction_init(self, wallet_id: str, body: dict[str, Any]) -> UserActionChallengeResponse:
        """
        Initialize Sign and Broadcast Transaction.

        Creates a user action challenge for external signing.

        Args:
            wallet_id: Wallet id.
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/{walletId}/transactions"
        path = path.replace("{walletId}", str(wallet_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    @deprecated("Use sign_and_broadcast_transaction_init instead.")
    def broadcast_transaction_init(self, wallet_id: str, body: dict[str, Any]) -> UserActionChallengeResponse:
        """Deprecated: use sign_and_broadcast_transaction_init instead."""
        return self.sign_and_broadcast_transaction_init(wallet_id=wallet_id, body=body)

    def sign_and_broadcast_transaction_complete(
        self, wallet_id: str, body: dict[str, Any], signed_challenge: SignUserActionChallengeRequest
    ) -> T.SignAndBroadcastTransactionResponse:
        """
        Complete Sign and Broadcast Transaction.

        Submits the signed challenge and makes the API request.

        Args:
            wallet_id: Wallet id.
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.SignAndBroadcastTransactionResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/wallets/{walletId}/transactions",
            path_params={"walletId": wallet_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.SignAndBroadcastTransactionResponse, response)

    @deprecated("Use sign_and_broadcast_transaction_complete instead.")
    def broadcast_transaction_complete(
        self, wallet_id: str, body: dict[str, Any], signed_challenge: SignUserActionChallengeRequest
    ) -> T.SignAndBroadcastTransactionResponse:
        """Deprecated: use sign_and_broadcast_transaction_complete instead."""
        return self.sign_and_broadcast_transaction_complete(
            wallet_id=wallet_id, body=body, signed_challenge=signed_challenge
        )

    def cancel_transaction_init(self, wallet_id: str, transaction_id: str) -> UserActionChallengeResponse:
        """
        Initialize Cancel Transaction.

        Creates a user action challenge for external signing.

        Args:
            wallet_id: Wallet id.
            transaction_id: Transaction id.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/{walletId}/transactions/{transactionId}/cancel"
        path = path.replace("{walletId}", str(wallet_id))
        path = path.replace("{transactionId}", str(transaction_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def cancel_transaction_complete(
        self, wallet_id: str, transaction_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.CancelTransactionResponse:
        """
        Complete Cancel Transaction.

        Submits the signed challenge and makes the API request.

        Args:
            wallet_id: Wallet id.
            transaction_id: Transaction id.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.CancelTransactionResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/wallets/{walletId}/transactions/{transactionId}/cancel",
            path_params={"walletId": wallet_id, "transactionId": transaction_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.CancelTransactionResponse, response)

    def cancel_transfer_init(self, wallet_id: str, transfer_id: str) -> UserActionChallengeResponse:
        """
        Initialize Cancel Transfer.

        Creates a user action challenge for external signing.

        Args:
            wallet_id: Wallet id.
            transfer_id: Transfer id.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/{walletId}/transfers/{transferId}/cancel"
        path = path.replace("{walletId}", str(wallet_id))
        path = path.replace("{transferId}", str(transfer_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def cancel_transfer_complete(
        self, wallet_id: str, transfer_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.CancelTransferResponse:
        """
        Complete Cancel Transfer.

        Submits the signed challenge and makes the API request.

        Args:
            wallet_id: Wallet id.
            transfer_id: Transfer id.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.CancelTransferResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/wallets/{walletId}/transfers/{transferId}/cancel",
            path_params={"walletId": wallet_id, "transferId": transfer_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.CancelTransferResponse, response)

    def canton_ledger_api_proxy(self, wallet_id: str, body: T.CantonLedgerApiProxyRequest) -> dict[str, Any]:
        """
        Proxy a request to the Canton Ledger API.

        Proxies a request to the Canton Ledger API associated with this wallet, using the validator's OAuth2 credentials. Restricted to a curated allow-list of read-style resources. Used to satisfy the Canton WalletConnect `canton_ledgerApi` method.

        Args:
            wallet_id: Wallet id.
            body: Request body.

        Returns:
            dict[str, Any]: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/wallets/{walletId}/canton/ledger-api",
            path_params={"walletId": wallet_id},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(dict[str, Any], response)

    @deprecated("Use canton_ledger_api_proxy instead.")
    def proxy_a_request_to_the_canton_ledger_api(
        self, wallet_id: str, body: T.CantonLedgerApiProxyRequest
    ) -> dict[str, Any]:
        """Deprecated: use canton_ledger_api_proxy instead."""
        return self.canton_ledger_api_proxy(wallet_id=wallet_id, body=body)

    def speed_up_transaction_init(self, wallet_id: str, transaction_id: str) -> UserActionChallengeResponse:
        """
        Initialize Speed Up Transaction.

        Creates a user action challenge for external signing.

        Args:
            wallet_id: Wallet id.
            transaction_id: Transaction id.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/{walletId}/transactions/{transactionId}/speed-up"
        path = path.replace("{walletId}", str(wallet_id))
        path = path.replace("{transactionId}", str(transaction_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def speed_up_transaction_complete(
        self, wallet_id: str, transaction_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.SpeedUpTransactionResponse:
        """
        Complete Speed Up Transaction.

        Submits the signed challenge and makes the API request.

        Args:
            wallet_id: Wallet id.
            transaction_id: Transaction id.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.SpeedUpTransactionResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/wallets/{walletId}/transactions/{transactionId}/speed-up",
            path_params={"walletId": wallet_id, "transactionId": transaction_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.SpeedUpTransactionResponse, response)

    def speed_up_transfer_init(self, wallet_id: str, transfer_id: str) -> UserActionChallengeResponse:
        """
        Initialize Speed Up Transfer.

        Creates a user action challenge for external signing.

        Args:
            wallet_id: Wallet id.
            transfer_id: Transfer id.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/{walletId}/transfers/{transferId}/speed-up"
        path = path.replace("{walletId}", str(wallet_id))
        path = path.replace("{transferId}", str(transfer_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def speed_up_transfer_complete(
        self, wallet_id: str, transfer_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.SpeedUpTransferResponse:
        """
        Complete Speed Up Transfer.

        Submits the signed challenge and makes the API request.

        Args:
            wallet_id: Wallet id.
            transfer_id: Transfer id.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.SpeedUpTransferResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/wallets/{walletId}/transfers/{transferId}/speed-up",
            path_params={"walletId": wallet_id, "transferId": transfer_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.SpeedUpTransferResponse, response)

    def list_wallets(self, query: T.ListWalletsQuery | None = None) -> T.ListWalletsResponse:
        """
        List Wallets.

        Retrieves the list of Wallets in your organization. You can filter the results by owner (either by owner id or owner username). To find wallets by tag, external id, name, network, status or token held, use [Search Wallets](https://docs.dfns.co/api-reference/wallets/search-wallets). Pagination is supported via limit and paginationToken parameters.

        Args:
            query: Query parameters.

        Returns:
            T.ListWalletsResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/wallets",
            path_params={},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListWalletsResponse, response)

    def create_wallet_init(self, body: T.CreateWalletRequest) -> UserActionChallengeResponse:
        """
        Initialize Create Wallet.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def create_wallet_complete(
        self, body: T.CreateWalletRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.CreateWalletResponse:
        """
        Complete Create Wallet.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.CreateWalletResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/wallets",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.CreateWalletResponse, response)

    def get_transaction(self, wallet_id: str, transaction_id: str) -> T.GetTransactionResponse:
        """
        Get Transaction.

        Retrieve information about a specific transaction.

        Args:
            wallet_id: Wallet id.
            transaction_id: Transaction id.

        Returns:
            T.GetTransactionResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/wallets/{walletId}/transactions/{transactionId}",
            path_params={"walletId": wallet_id, "transactionId": transaction_id},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetTransactionResponse, response)

    def get_transfer(self, wallet_id: str, transfer_id: str) -> T.GetTransferResponse:
        """
        Get Transfer.

        Retrieves a Wallet Transfer Request by its ID.

        Args:
            wallet_id: Wallet id.
            transfer_id: Transfer id.

        Returns:
            T.GetTransferResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/wallets/{walletId}/transfers/{transferId}",
            path_params={"walletId": wallet_id, "transferId": transfer_id},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetTransferResponse, response)

    def get_wallet(self, wallet_id: str) -> T.GetWalletResponse:
        """
        Get Wallet.

        Retrieves a Wallet information by its ID.

        Args:
            wallet_id: The wallet to retrieve.

        Returns:
            T.GetWalletResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/wallets/{walletId}",
            path_params={"walletId": wallet_id},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetWalletResponse, response)

    def update_wallet_init(self, wallet_id: str, body: T.UpdateWalletRequest) -> UserActionChallengeResponse:
        """
        Initialize Update Wallet.

        Creates a user action challenge for external signing.

        Args:
            wallet_id: Path parameter.
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/{walletId}"
        path = path.replace("{walletId}", str(wallet_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def update_wallet_complete(
        self, wallet_id: str, body: T.UpdateWalletRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.UpdateWalletResponse:
        """
        Complete Update Wallet.

        Submits the signed challenge and makes the API request.

        Args:
            wallet_id: Path parameter.
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.UpdateWalletResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/wallets/{walletId}",
            path_params={"walletId": wallet_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.UpdateWalletResponse, response)

    def get_wallet_assets(
        self, wallet_id: str, query: T.GetWalletAssetsQuery | None = None
    ) -> T.GetWalletAssetsResponse:
        """
        Get Wallet Assets.

        Retrieves a list of assets owned by the specified wallet.  Return values vary by chain as shown below. Each asset includes its current USD market price (`quotes`); pass `netWorth=true` to also return the wallet's total USD value (net worth).

        Args:
            wallet_id: Path parameter.
            query: Query parameters.

        Returns:
            T.GetWalletAssetsResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/wallets/{walletId}/assets",
            path_params={"walletId": wallet_id},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetWalletAssetsResponse, response)

    def get_wallet_history(
        self, wallet_id: str, query: T.GetWalletHistoryQuery | None = None
    ) -> T.GetWalletHistoryResponse:
        """
                Get Wallet History.

                Retrieves a list of historical on chain activities for the specified wallet.

        The list reflects the indexed on-chain activity: it includes confirmed transactions only.

        If you need to list your on-going or failed transactions please use the related endpoints (
        [List Transfers](https://docs.dfns.co/api-reference/wallets/list-transfers) or
        [List Transactions](https://docs.dfns.co/api-reference/wallets/list-transactions)
        depending on the API you are using).

                Args:
                    wallet_id: Wallet you want to get the history from.
                    query: Query parameters.

                Returns:
                    T.GetWalletHistoryResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/wallets/{walletId}/history",
            path_params={"walletId": wallet_id},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetWalletHistoryResponse, response)

    def get_wallet_nfts(self, wallet_id: str) -> T.GetWalletNftsResponse:
        """
        Get Wallet Nfts.

        Retrieves a list of NFTs owned by the specified Wallet.

        Args:
            wallet_id: Path parameter.

        Returns:
            T.GetWalletNftsResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/wallets/{walletId}/nfts",
            path_params={"walletId": wallet_id},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetWalletNftsResponse, response)

    def import_wallet_init(self, body: T.ImportWalletRequest) -> UserActionChallengeResponse:
        """
        Initialize Import Wallet.

        Creates a user action challenge for external signing.

        Args:
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/import"
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def import_wallet_complete(
        self, body: T.ImportWalletRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.ImportWalletResponse:
        """
        Complete Import Wallet.

        Submits the signed challenge and makes the API request.

        Args:
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.ImportWalletResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/wallets/import",
            path_params={},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.ImportWalletResponse, response)

    def list_transfers(self, wallet_id: str, query: T.ListTransfersQuery | None = None) -> T.ListTransfersResponse:
        """
        List Transfers.

        Retrieves a list of transfer requests for the specified wallet.

        Args:
            wallet_id: Wallet id.
            query: Query parameters.

        Returns:
            T.ListTransfersResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/wallets/{walletId}/transfers",
            path_params={"walletId": wallet_id},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListTransfersResponse, response)

    def transfer_asset_init(self, wallet_id: str, body: dict[str, Any]) -> UserActionChallengeResponse:
        """
        Initialize Transfer Asset.

        Creates a user action challenge for external signing.

        Args:
            wallet_id: The source wallet id (`wa-...`).
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/{walletId}/transfers"
        path = path.replace("{walletId}", str(wallet_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="POST",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def transfer_asset_complete(
        self, wallet_id: str, body: dict[str, Any], signed_challenge: SignUserActionChallengeRequest
    ) -> T.TransferAssetResponse:
        """
        Complete Transfer Asset.

        Submits the signed challenge and makes the API request.

        Args:
            wallet_id: The source wallet id (`wa-...`).
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.TransferAssetResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="POST",
            path="/wallets/{walletId}/transfers",
            path_params={"walletId": wallet_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.TransferAssetResponse, response)

    def search_wallets(self, body: T.SearchWalletsRequest) -> T.SearchWalletsResponse:
        """
                Search Wallets.

                Searches the wallets of your organization: find a wallet from an identifier you already have, from a word in its name, or from a token it holds, and narrow the results with filters.

        **How `q` matches**

        `q` is compared with five kinds of identifier, then with wallet names. Unless `sort` is set, results come in the order below.

        *Identifiers*, matched exactly:

        | If `q` is | Example | You get |
        | --- | --- | --- |
        | a wallet id | `wa-1f04s-lqc9q-xxxxxxxxxxxxxxxx` | that wallet |
        | an external id | `cust-00412` | that wallet, followed by the exact and prefix name matches |
        | a vault id | `vlt-2b9kq-7m4rt-xxxxxxxxxxxxxxxx` | the wallets of that vault |
        | an address, in any case | `0x00e3495cf6af59008f22ffaf32d4c92ac33dac47` | the wallets at that address |
        | the hash of a transfer or transaction made from one of your wallets | `0x8e88793607610a83798eb5ec6dde861f3e459c7e4a22e78b0d2e675b86d0d1e7` | the wallet that made it |

        A wallet id, vault id, address or hash match returns only those wallets, with no name matches.

        *Names*, ignoring case and accents. For a wallet named `Trading Hot Wallet`:

        1. **Exact:** the name is the text, as with `trading hot wallet`.
        2. **Prefix:** the name starts with the text, as with `trad`.
        3. **Loose:** the name contains the text, or matches it with a small typo, as with `wallet` or `tradng`. Loose matches are left out when an identifier matches, when a wallet has the exact name, and when `matching` is `precise`.

        Without `q`, every wallet that passes the filters is returned.

        **Filters** all apply together. `filters.asset` returns the wallets holding a positive balance of a token. Archived wallets are left out unless `filters.statuses` includes `Archived`.

        **Order.** By default, results are ranked by relevance when `q` is set, by the filtered token's balance (largest first) with an asset filter, and newest first otherwise. `sort` orders by `name` or `dateCreated` instead. With an asset filter, the only accepted sort is `assetBalance`.

        **Pages.** A page holds up to `limit` wallets (50 by default, at most 500). For the next page, send the same body again with `paginationToken` set to the `nextPageToken` of the previous response, and keep the rest of the body unchanged: a token only continues the order it was issued for. See [Pagination](https://docs.dfns.co/api-reference/pagination).

        **Balances.** With `includeAssets`, each wallet carries the balances Dfns last recorded for it, each with the `blockNumber` of the last change Dfns recorded to it. Search never reads balances live from the chain: on networks Dfns does not index, [Get Wallet Assets](https://docs.dfns.co/api-reference/wallets/get-wallet-assets) refreshes the native balance. To read the balances of many wallets, by id or across the organization, use `POST /wallets/assets/batch-get`.

        **Incomplete results.** A very broad search on a large organization can reach an internal cap. The response then carries `partial: 'capped'`: the results are a subset of the matches and paging ends early. Narrow the search with a longer term or another filter to get a complete answer.

        **Errors** (see [Error codes](https://docs.dfns.co/api-reference/error-codes)):

        * `400` with `details.kind` `SearchTimeout`: the search could not finish in time. The message says what to change: a longer search term, fewer filters, or ordering by date instead of name.
        * `400` with `details.kind` `UnsupportedAssetSelector`: `filters.asset.token` is not supported yet. Use `filters.asset.symbol`.
        * `503` with `details.kind` `DependencyUnavailable`: search is briefly unavailable. Retry the request.

        Requires the `Wallets:Read` permission. Not available to end users of delegated wallets, because a search spans the whole organization.

                Args:
                    body: Request body.

                Returns:
                    T.SearchWalletsResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/wallets/search",
            path_params={},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(T.SearchWalletsResponse, response)

    def tag_wallet_init(self, wallet_id: str, body: T.TagWalletRequest) -> UserActionChallengeResponse:
        """
        Initialize Tag Wallet.

        Creates a user action challenge for external signing.

        Args:
            wallet_id: Path parameter.
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/{walletId}/tags"
        path = path.replace("{walletId}", str(wallet_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def tag_wallet_complete(
        self, wallet_id: str, body: T.TagWalletRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.TagWalletResponse:
        """
        Complete Tag Wallet.

        Submits the signed challenge and makes the API request.

        Args:
            wallet_id: Path parameter.
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.TagWalletResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/wallets/{walletId}/tags",
            path_params={"walletId": wallet_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.TagWalletResponse, response)

    def untag_wallet_init(self, wallet_id: str, body: T.UntagWalletRequest) -> UserActionChallengeResponse:
        """
        Initialize Untag Wallet.

        Creates a user action challenge for external signing.

        Args:
            wallet_id: Path parameter.
            body: Request body.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/{walletId}/tags"
        path = path.replace("{walletId}", str(wallet_id))
        payload = json.dumps(body, separators=(",", ":")) if body else ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="DELETE",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def untag_wallet_complete(
        self, wallet_id: str, body: T.UntagWalletRequest, signed_challenge: SignUserActionChallengeRequest
    ) -> T.UntagWalletResponse:
        """
        Complete Untag Wallet.

        Submits the signed challenge and makes the API request.

        Args:
            wallet_id: Path parameter.
            body: Request body.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.UntagWalletResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="DELETE",
            path="/wallets/{walletId}/tags",
            path_params={"walletId": wallet_id},
            query_params=None,
            body=body,
            user_action=user_action_token,
        )
        return cast(T.UntagWalletResponse, response)

    def get_offer(self, wallet_id: str, offer_id: str) -> T.GetOfferResponse:
        """
        Get Offer.

        Retrieve information about a specific offer received on your wallet.

        Args:
            wallet_id: Wallet id.
            offer_id: Offer id.

        Returns:
            T.GetOfferResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/wallets/{walletId}/offers/{offerId}",
            path_params={"walletId": wallet_id, "offerId": offer_id},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetOfferResponse, response)

    def list_offers(self, wallet_id: str, query: T.ListOffersQuery | None = None) -> T.ListOffersResponse:
        """
        List Offers.

        List all offers received on a specific wallet.

        Args:
            wallet_id: Wallet id.
            query: Query parameters.

        Returns:
            T.ListOffersResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/wallets/{walletId}/offers",
            path_params={"walletId": wallet_id},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListOffersResponse, response)

    def accept_offer_init(self, wallet_id: str, offer_id: str) -> UserActionChallengeResponse:
        """
        Initialize Accept Offer.

        Creates a user action challenge for external signing.

        Args:
            wallet_id: Wallet id.
            offer_id: Offer id.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/{walletId}/offers/{offerId}/accept"
        path = path.replace("{walletId}", str(wallet_id))
        path = path.replace("{offerId}", str(offer_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def accept_offer_complete(
        self, wallet_id: str, offer_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.AcceptOfferResponse:
        """
        Complete Accept Offer.

        Submits the signed challenge and makes the API request.

        Args:
            wallet_id: Wallet id.
            offer_id: Offer id.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.AcceptOfferResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/wallets/{walletId}/offers/{offerId}/accept",
            path_params={"walletId": wallet_id, "offerId": offer_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.AcceptOfferResponse, response)

    def reject_offer_init(self, wallet_id: str, offer_id: str) -> UserActionChallengeResponse:
        """
        Initialize Reject Offer.

        Creates a user action challenge for external signing.

        Args:
            wallet_id: Wallet id.
            offer_id: Offer id.

        Returns:
            UserActionChallengeResponse: The challenge to sign externally.
        """  # noqa: E501
        path = "/wallets/{walletId}/offers/{offerId}/reject"
        path = path.replace("{walletId}", str(wallet_id))
        path = path.replace("{offerId}", str(offer_id))
        payload = ""

        return BaseAuthApi.create_user_action_challenge(
            self._http,
            user_action_http_method="PUT",
            user_action_http_path=path,
            user_action_payload=payload,
        )

    def reject_offer_complete(
        self, wallet_id: str, offer_id: str, signed_challenge: SignUserActionChallengeRequest
    ) -> T.RejectOfferResponse:
        """
        Complete Reject Offer.

        Submits the signed challenge and makes the API request.

        Args:
            wallet_id: Wallet id.
            offer_id: Offer id.
            signed_challenge: The signed challenge from external signing.

        Returns:
            T.RejectOfferResponse: The API response.
        """  # noqa: E501
        user_action_result = BaseAuthApi.sign_user_action_challenge(self._http, signed_challenge)
        user_action_token = user_action_result["userAction"]

        response = self._http.request_with_user_action(
            method="PUT",
            path="/wallets/{walletId}/offers/{offerId}/reject",
            path_params={"walletId": wallet_id, "offerId": offer_id},
            query_params=None,
            body=None,
            user_action=user_action_token,
        )
        return cast(T.RejectOfferResponse, response)

    def list_org_wallet_history(self, query: T.ListOrgWalletHistoryQuery) -> dict[str, Any] | str:
        """
        List Org Wallet History.

        Retrieve the transaction history across all wallets within a specified timeframe. The time range is unbounded, but the CSV export is capped at 100,000 rows.

        Args:
            query: Query parameters.

        Returns:
            dict[str, Any] | str: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/wallets/all/history",
            path_params={},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(dict[str, Any] | str, response)
