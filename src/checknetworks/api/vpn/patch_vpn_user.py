from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.patch_vpn_user_body import PatchVpnUserBody
from ...models.patch_vpn_user_response_200 import PatchVpnUserResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: PatchVpnUserBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/vpn/users/{id}".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PatchVpnUserResponse200 | None:
    if response.status_code == 200:
        response_200 = PatchVpnUserResponse200.from_dict(response.json())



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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PatchVpnUserResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: PatchVpnUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchVpnUserResponse200]:
    """ Update a VPN User

     Renames a user, moves it to another of your groups, or gives it to
    another end user (null for none). A field you leave out is kept. Its
    certificate, address and profile stay the same, so nothing needs
    downloading again.

    A suspended user answers `409`. So does a move to an end user you bill
    while nothing prices a VPN user for them, such as a retail price or a
    markup.

    It also sets your own `externalRef` and `metadata` on the user. A
    suspended user can take them too, when the request changes nothing
    else. A reference another of your VPN users holds is a `422`, and
    nothing changes.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (PatchVpnUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchVpnUserResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: PatchVpnUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchVpnUserResponse200 | None:
    """ Update a VPN User

     Renames a user, moves it to another of your groups, or gives it to
    another end user (null for none). A field you leave out is kept. Its
    certificate, address and profile stay the same, so nothing needs
    downloading again.

    A suspended user answers `409`. So does a move to an end user you bill
    while nothing prices a VPN user for them, such as a retail price or a
    markup.

    It also sets your own `externalRef` and `metadata` on the user. A
    suspended user can take them too, when the request changes nothing
    else. A reference another of your VPN users holds is a `422`, and
    nothing changes.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (PatchVpnUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchVpnUserResponse200
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: PatchVpnUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchVpnUserResponse200]:
    """ Update a VPN User

     Renames a user, moves it to another of your groups, or gives it to
    another end user (null for none). A field you leave out is kept. Its
    certificate, address and profile stay the same, so nothing needs
    downloading again.

    A suspended user answers `409`. So does a move to an end user you bill
    while nothing prices a VPN user for them, such as a retail price or a
    markup.

    It also sets your own `externalRef` and `metadata` on the user. A
    suspended user can take them too, when the request changes nothing
    else. A reference another of your VPN users holds is a `422`, and
    nothing changes.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (PatchVpnUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchVpnUserResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: PatchVpnUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchVpnUserResponse200 | None:
    """ Update a VPN User

     Renames a user, moves it to another of your groups, or gives it to
    another end user (null for none). A field you leave out is kept. Its
    certificate, address and profile stay the same, so nothing needs
    downloading again.

    A suspended user answers `409`. So does a move to an end user you bill
    while nothing prices a VPN user for them, such as a retail price or a
    markup.

    It also sets your own `externalRef` and `metadata` on the user. A
    suspended user can take them too, when the request changes nothing
    else. A reference another of your VPN users holds is a `422`, and
    nothing changes.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (PatchVpnUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchVpnUserResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
