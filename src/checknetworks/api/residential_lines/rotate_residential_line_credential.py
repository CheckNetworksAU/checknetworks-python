from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.rotate_residential_line_credential_response_200 import RotateResidentialLineCredentialResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    username: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/residential-lines/{username}/credential/rotate".format(username=quote(str(username), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RotateResidentialLineCredentialResponse200 | None:
    if response.status_code == 200:
        response_200 = RotateResidentialLineCredentialResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | RotateResidentialLineCredentialResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    username: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RotateResidentialLineCredentialResponse200]:
    """ Rotate Residential Line SIP Password

     >**Required Scope(s):** voice:update

    Rolls a new, generated SIP password onto the line's credential and
    returns it **once**, as Update Password on the portal's line page does.
    The username does not change.

    **The old password stops working at once.** An ATA or phone still using
    it fails its next registration or call until it has the new one.

    Send an `Idempotency-Key`. A retry with the same key replays the first
    answer, with the same password, rather than rotating twice. A cancelled
    line answers 422.

    Args:
        username (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RotateResidentialLineCredentialResponse200]
     """


    kwargs = _get_kwargs(
        username=username,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    username: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | RotateResidentialLineCredentialResponse200 | None:
    """ Rotate Residential Line SIP Password

     >**Required Scope(s):** voice:update

    Rolls a new, generated SIP password onto the line's credential and
    returns it **once**, as Update Password on the portal's line page does.
    The username does not change.

    **The old password stops working at once.** An ATA or phone still using
    it fails its next registration or call until it has the new one.

    Send an `Idempotency-Key`. A retry with the same key replays the first
    answer, with the same password, rather than rotating twice. A cancelled
    line answers 422.

    Args:
        username (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RotateResidentialLineCredentialResponse200
     """


    return sync_detailed(
        username=username,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    username: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RotateResidentialLineCredentialResponse200]:
    """ Rotate Residential Line SIP Password

     >**Required Scope(s):** voice:update

    Rolls a new, generated SIP password onto the line's credential and
    returns it **once**, as Update Password on the portal's line page does.
    The username does not change.

    **The old password stops working at once.** An ATA or phone still using
    it fails its next registration or call until it has the new one.

    Send an `Idempotency-Key`. A retry with the same key replays the first
    answer, with the same password, rather than rotating twice. A cancelled
    line answers 422.

    Args:
        username (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RotateResidentialLineCredentialResponse200]
     """


    kwargs = _get_kwargs(
        username=username,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    username: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | RotateResidentialLineCredentialResponse200 | None:
    """ Rotate Residential Line SIP Password

     >**Required Scope(s):** voice:update

    Rolls a new, generated SIP password onto the line's credential and
    returns it **once**, as Update Password on the portal's line page does.
    The username does not change.

    **The old password stops working at once.** An ATA or phone still using
    it fails its next registration or call until it has the new one.

    Send an `Idempotency-Key`. A retry with the same key replays the first
    answer, with the same password, rather than rotating twice. A cancelled
    line answers 422.

    Args:
        username (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RotateResidentialLineCredentialResponse200
     """


    return (await asyncio_detailed(
        username=username,
client=client,
idempotency_key=idempotency_key,

    )).parsed
