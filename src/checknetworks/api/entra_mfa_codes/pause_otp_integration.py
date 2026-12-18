from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.pause_otp_integration_body import PauseOtpIntegrationBody
from ...models.pause_otp_integration_response_200 import PauseOtpIntegrationResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    integration_id: UUID,
    *,
    body: PauseOtpIntegrationBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/otp-integrations/{integration_id}/pause".format(integration_id=quote(str(integration_id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PauseOtpIntegrationResponse200 | None:
    if response.status_code == 200:
        response_200 = PauseOtpIntegrationResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PauseOtpIntegrationResponse200]:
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
    body: PauseOtpIntegrationBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PauseOtpIntegrationResponse200]:
    """ Pause an Entra MFA Integration

     >**Required Scope(s):** otp-integrations:write

    Pauses the integration: each code it is asked for is refused with `422`
    `paused` until it is resumed. Its token keeps working, so resuming needs
    nothing in Entra. A closed integration is a `422`.

    Args:
        integration_id (UUID):
        idempotency_key (str | Unset):
        body (PauseOtpIntegrationBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PauseOtpIntegrationResponse200]
     """


    kwargs = _get_kwargs(
        integration_id=integration_id,
body=body,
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
    body: PauseOtpIntegrationBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PauseOtpIntegrationResponse200 | None:
    """ Pause an Entra MFA Integration

     >**Required Scope(s):** otp-integrations:write

    Pauses the integration: each code it is asked for is refused with `422`
    `paused` until it is resumed. Its token keeps working, so resuming needs
    nothing in Entra. A closed integration is a `422`.

    Args:
        integration_id (UUID):
        idempotency_key (str | Unset):
        body (PauseOtpIntegrationBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PauseOtpIntegrationResponse200
     """


    return sync_detailed(
        integration_id=integration_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    integration_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PauseOtpIntegrationBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PauseOtpIntegrationResponse200]:
    """ Pause an Entra MFA Integration

     >**Required Scope(s):** otp-integrations:write

    Pauses the integration: each code it is asked for is refused with `422`
    `paused` until it is resumed. Its token keeps working, so resuming needs
    nothing in Entra. A closed integration is a `422`.

    Args:
        integration_id (UUID):
        idempotency_key (str | Unset):
        body (PauseOtpIntegrationBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PauseOtpIntegrationResponse200]
     """


    kwargs = _get_kwargs(
        integration_id=integration_id,
body=body,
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
    body: PauseOtpIntegrationBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PauseOtpIntegrationResponse200 | None:
    """ Pause an Entra MFA Integration

     >**Required Scope(s):** otp-integrations:write

    Pauses the integration: each code it is asked for is refused with `422`
    `paused` until it is resumed. Its token keeps working, so resuming needs
    nothing in Entra. A closed integration is a `422`.

    Args:
        integration_id (UUID):
        idempotency_key (str | Unset):
        body (PauseOtpIntegrationBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PauseOtpIntegrationResponse200
     """


    return (await asyncio_detailed(
        integration_id=integration_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
