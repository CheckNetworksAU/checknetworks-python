from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.rotate_voice_application_secret_response_200 import RotateVoiceApplicationSecretResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    application_id: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/voice/applications/{application_id}/secret/rotate".format(application_id=quote(str(application_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RotateVoiceApplicationSecretResponse200 | None:
    if response.status_code == 200:
        response_200 = RotateVoiceApplicationSecretResponse200.from_dict(response.json())



        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | RotateVoiceApplicationSecretResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    application_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RotateVoiceApplicationSecretResponse200]:
    """ Rotate an Application's Signing Secret

     >**Required Scope(s):** voice:update

    Makes a new signing secret and returns it **once**. A retry with the same
    `Idempotency-Key` returns it again for 24 hours only, then answers `410`.

    For 24 hours both secrets sign each event: `X-CN-Signature` has a `v1`
    for each. `previousSecretExpiresAt` says when the old one stops. A new
    stream's WebSocket is signed with the new secret at once, so check it
    against both until you have changed over.

    A second rotation inside the 24 hours ends the first secret at once.

    Args:
        application_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RotateVoiceApplicationSecretResponse200]
     """


    kwargs = _get_kwargs(
        application_id=application_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    application_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | RotateVoiceApplicationSecretResponse200 | None:
    """ Rotate an Application's Signing Secret

     >**Required Scope(s):** voice:update

    Makes a new signing secret and returns it **once**. A retry with the same
    `Idempotency-Key` returns it again for 24 hours only, then answers `410`.

    For 24 hours both secrets sign each event: `X-CN-Signature` has a `v1`
    for each. `previousSecretExpiresAt` says when the old one stops. A new
    stream's WebSocket is signed with the new secret at once, so check it
    against both until you have changed over.

    A second rotation inside the 24 hours ends the first secret at once.

    Args:
        application_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RotateVoiceApplicationSecretResponse200
     """


    return sync_detailed(
        application_id=application_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    application_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RotateVoiceApplicationSecretResponse200]:
    """ Rotate an Application's Signing Secret

     >**Required Scope(s):** voice:update

    Makes a new signing secret and returns it **once**. A retry with the same
    `Idempotency-Key` returns it again for 24 hours only, then answers `410`.

    For 24 hours both secrets sign each event: `X-CN-Signature` has a `v1`
    for each. `previousSecretExpiresAt` says when the old one stops. A new
    stream's WebSocket is signed with the new secret at once, so check it
    against both until you have changed over.

    A second rotation inside the 24 hours ends the first secret at once.

    Args:
        application_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RotateVoiceApplicationSecretResponse200]
     """


    kwargs = _get_kwargs(
        application_id=application_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    application_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | RotateVoiceApplicationSecretResponse200 | None:
    """ Rotate an Application's Signing Secret

     >**Required Scope(s):** voice:update

    Makes a new signing secret and returns it **once**. A retry with the same
    `Idempotency-Key` returns it again for 24 hours only, then answers `410`.

    For 24 hours both secrets sign each event: `X-CN-Signature` has a `v1`
    for each. `previousSecretExpiresAt` says when the old one stops. A new
    stream's WebSocket is signed with the new secret at once, so check it
    against both until you have changed over.

    A second rotation inside the 24 hours ends the first secret at once.

    Args:
        application_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RotateVoiceApplicationSecretResponse200
     """


    return (await asyncio_detailed(
        application_id=application_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
