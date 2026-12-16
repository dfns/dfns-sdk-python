"""Client for the networks domain."""

from typing import Any, Literal, cast

from typing_extensions import deprecated

from ..._internal import HttpClient
from . import types as T


class NetworksClient:
    """Client for networks operations."""

    def __init__(self, http_client: HttpClient):
        self._http = http_client

    def estimate_fees(self, query: T.EstimateFeesQuery) -> dict[str, Any]:
        """
                Estimate Fees.

                Gets real-time fee details for a given network, allowing users to make decisions based on their preferences for transaction speed/priority. Three levels of priority will be displayed: `slow`, `standard`, `fast`.

        Legacy (pre-London) EVM networks such as Ethereum Classic do not support EIP-1559 fee estimation and are not listed here. When broadcasting on those networks, omit `priority` and a legacy `gasPrice` is filled automatically.

                Args:
                    query: Query parameters.

                Returns:
                    dict[str, Any]: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/networks/fees",
            path_params={},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(dict[str, Any], response)

    @deprecated("Use estimate_fees instead.")
    def get_fees(self, query: T.EstimateFeesQuery) -> dict[str, Any]:
        """Deprecated: use estimate_fees instead."""
        return self.estimate_fees(query=query)

    def call_function(self, network: str, body: T.CallFunctionRequest) -> dict[str, Any]:
        """
              Call Function.

              Call a read-only function on a smart contract. In Solidity, these are functions with the state mutability set to `view`.

        <Note>
        Currently only works on EVM compatible chains.
        </Note>

              Args:
                  network: Network name formatted in kebab case
                  body: Request body.

              Returns:
                  dict[str, Any]: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/networks/{network}/call-function",
            path_params={"network": network},
            query_params=None,
            body=body,
            requires_signature=False,
        )
        return cast(dict[str, Any], response)

    def get_canton_validator(
        self, network: Literal["canton", "canton-devnet", "canton-testnet"], validator_id: str
    ) -> T.GetCantonValidatorResponse:
        """
        Get Canton Validator.

        Return a configured Canton Validator in your organization.

        Args:
            network: Path parameter.
            validator_id: Path parameter.

        Returns:
            T.GetCantonValidatorResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/networks/{network}/validators/{validatorId}",
            path_params={"network": network, "validatorId": validator_id},
            query_params=None,
            body=None,
            requires_signature=False,
        )
        return cast(T.GetCantonValidatorResponse, response)

    def update_canton_validator(
        self,
        network: Literal["canton", "canton-devnet", "canton-testnet"],
        validator_id: str,
        body: T.UpdateCantonValidatorRequest,
    ) -> T.UpdateCantonValidatorResponse:
        """
              Update Canton Validator.

              Update an existing Canton Validator configuration.

        Read details about the process [here](https://docs.dfns.co/networks/canton).

              Args:
                  network: Path parameter.
                  validator_id: Path parameter.
                  body: Request body.

              Returns:
                  T.UpdateCantonValidatorResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="PUT",
            path="/networks/{network}/validators/{validatorId}",
            path_params={"network": network, "validatorId": validator_id},
            query_params=None,
            body=body,
            requires_signature=True,
        )
        return cast(T.UpdateCantonValidatorResponse, response)

    def delete_canton_validator(
        self, network: Literal["canton", "canton-devnet", "canton-testnet"], validator_id: str
    ) -> T.DeleteCantonValidatorResponse:
        """
        Delete Canton Validator.

        Delete a specific Canton Validator configuration.

        Args:
            network: Path parameter.
            validator_id: Path parameter.

        Returns:
            T.DeleteCantonValidatorResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="DELETE",
            path="/networks/{network}/validators/{validatorId}",
            path_params={"network": network, "validatorId": validator_id},
            query_params=None,
            body=None,
            requires_signature=True,
        )
        return cast(T.DeleteCantonValidatorResponse, response)

    def list_canton_validators(
        self,
        network: Literal["canton", "canton-devnet", "canton-testnet"],
        query: T.ListCantonValidatorsQuery | None = None,
    ) -> T.ListCantonValidatorsResponse:
        """
        List Canton Validators.

        Retrieve the list of configured Canton Validators in your organization.

        Args:
            network: Path parameter.
            query: Query parameters.

        Returns:
            T.ListCantonValidatorsResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="GET",
            path="/networks/{network}/validators",
            path_params={"network": network},
            query_params=query,
            body=None,
            requires_signature=False,
        )
        return cast(T.ListCantonValidatorsResponse, response)

    def create_canton_validator(
        self, network: Literal["canton", "canton-devnet", "canton-testnet"], body: dict[str, Any]
    ) -> T.CreateCantonValidatorResponse:
        """
              Create Canton Validator.

              Link a Canton Validator to your organization. This is required in order to create wallets or interact with the Canton network.

        The `Shared` option allows you to use a shared validator hosted by Dfns and get started in seconds, while the `Custom` option allows you to connect your own validator and ledger nodes using OAuth2 authentication.

        Read details about the process [here](https://docs.dfns.co/networks/canton).

              Args:
                  network: Path parameter.
                  body: Request body.

              Returns:
                  T.CreateCantonValidatorResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/networks/{network}/validators",
            path_params={"network": network},
            query_params=None,
            body=body,
            requires_signature=True,
        )
        return cast(T.CreateCantonValidatorResponse, response)

    def reindex_transaction(self, network: str, body: T.ReindexTransactionRequest) -> T.ReindexTransactionResponse:
        """
              Reindex Transaction.

              Re-index a finalized transaction that is missing from your wallets' history. A transaction that is already indexed is not processed again.

        <Note>
        Limited to 10 requests per organization per 10 minutes.
        </Note>

              Args:
                  network: Network name formatted in kebab case
                  body: Request body.

              Returns:
                  T.ReindexTransactionResponse: The API response.
        """  # noqa: E501
        response = self._http.request(
            method="POST",
            path="/networks/{network}/transactions/reindex",
            path_params={"network": network},
            query_params=None,
            body=body,
            requires_signature=True,
        )
        return cast(T.ReindexTransactionResponse, response)
