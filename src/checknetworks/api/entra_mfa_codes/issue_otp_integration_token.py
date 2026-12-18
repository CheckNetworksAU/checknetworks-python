from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.issue_otp_integration_token_response_201 import IssueOtpIntegrationTokenResponse201
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    integration_id: UUID,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/otp-integrations/{integration_id}/token".format(integration_id=quote(str(integration_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | IssueOtpIntegrationTokenResponse201 | None:
    if response.status_code == 201:
        response_201 = IssueOtpIntegrationTokenResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())



        return response_410

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | IssueOtpIntegrationTokenResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    integration_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | IssueOtpIntegrationTokenResponse201]:
    """ Issue an Entra MFA Integration's Token

     >**Required Scope(s):** otp-integrations:write

    Issues the token the integration's adapter sends codes with, under
    `otp:send` alone. It is shown once, here. Put it in the tenant's Azure
    Key Vault. Issuing another replaces it: the last one stops working at
    once. A closed integration is a `422`.

    The token sends codes for this integration only, with `POST /otp`. It
    cannot read or change the integration, or call anything else.

    An `Idempotency-Key` is required: a retry with the same key answers with
    the same token, where a retry without one would replace the token you
    never saw. The same token comes back for 24 hours only. After that the
    retry answers `410` `idempotency_response_expired`, and issues nothing.

    Args:
        integration_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | IssueOtpIntegrationTokenResponse201]
     """


    kwargs = _get_kwargs(
        integration_id=integration_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    integration_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | IssueOtpIntegrationTokenResponse201 | None:
    """ Issue an Entra MFA Integration's Token

     >**Required Scope(s):** otp-integrations:write

    Issues the token the integration's adapter sends codes with, under
    `otp:send` alone. It is shown once, here. Put it in the tenant's Azure
    Key Vault. Issuing another replaces it: the last one stops working at
    once. A closed integration is a `422`.

    The token sends codes for this integration only, with `POST /otp`. It
    cannot read or change the integration, or call anything else.

    An `Idempotency-Key` is required: a retry with the same key answers with
    the same token, where a retry without one would replace the token you
    never saw. The same token comes back for 24 hours only. After that the
    retry answers `410` `idempotency_response_expired`, and issues nothing.

    Args:
        integration_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | IssueOtpIntegrationTokenResponse201
     """


    return sync_detailed(
        integration_id=integration_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    integration_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | IssueOtpIntegrationTokenResponse201]:
    """ Issue an Entra MFA Integration's Token

     >**Required Scope(s):** otp-integrations:write

    Issues the token the integration's adapter sends codes with, under
    `otp:send` alone. It is shown once, here. Put it in the tenant's Azure
    Key Vault. Issuing another replaces it: the last one stops working at
    once. A closed integration is a `422`.

    The token sends codes for this integration only, with `POST /otp`. It
    cannot read or change the integration, or call anything else.

    An `Idempotency-Key` is required: a retry with the same key answers with
    the same token, where a retry without one would replace the token you
    never saw. The same token comes back for 24 hours only. After that the
    retry answers `410` `idempotency_response_expired`, and issues nothing.

    Args:
        integration_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | IssueOtpIntegrationTokenResponse201]
     """


    kwargs = _get_kwargs(
        integration_id=integration_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    integration_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | IssueOtpIntegrationTokenResponse201 | None:
    """ Issue an Entra MFA Integration's Token

     >**Required Scope(s):** otp-integrations:write

    Issues the token the integration's adapter sends codes with, under
    `otp:send` alone. It is shown once, here. Put it in the tenant's Azure
    Key Vault. Issuing another replaces it: the last one stops working at
    once. A closed integration is a `422`.

    The token sends codes for this integration only, with `POST /otp`. It
    cannot read or change the integration, or call anything else.

    An `Idempotency-Key` is required: a retry with the same key answers with
    the same token, where a retry without one would replace the token you
    never saw. The same token comes back for 24 hours only. After that the
    retry answers `410` `idempotency_response_expired`, and issues nothing.

    Args:
        integration_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | IssueOtpIntegrationTokenResponse201
     """


    return (await asyncio_detailed(
        integration_id=integration_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
