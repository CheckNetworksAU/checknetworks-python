from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_data_network_body import UpdateDataNetworkBody
from ...models.update_data_network_response_200 import UpdateDataNetworkResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    network_id: UUID,
    *,
    body: UpdateDataNetworkBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/data/networks/{network_id}".format(network_id=quote(str(network_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateDataNetworkResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateDataNetworkResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateDataNetworkResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    network_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateDataNetworkBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateDataNetworkResponse200]:
    """ Update a Private Network (Not available yet)

     >**Required Scope(s):** data:update

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Renames the network, or sets your own reference and metadata on it. A
    field you leave out is left alone. A removed network answers `422`.

    On a routed network (not available yet), `breakout` switches its
    internet breakout on or off. On, the network gets one public address
    (`breakoutIp`), which every site's internet traffic leaves from; off,
    the sites reach each other and nothing else. We refuse it, with the reason, on another
    kind of network.

    Args:
        network_id (UUID):
        idempotency_key (str | Unset):
        body (UpdateDataNetworkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateDataNetworkResponse200]
     """


    kwargs = _get_kwargs(
        network_id=network_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    network_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateDataNetworkBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateDataNetworkResponse200 | None:
    """ Update a Private Network (Not available yet)

     >**Required Scope(s):** data:update

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Renames the network, or sets your own reference and metadata on it. A
    field you leave out is left alone. A removed network answers `422`.

    On a routed network (not available yet), `breakout` switches its
    internet breakout on or off. On, the network gets one public address
    (`breakoutIp`), which every site's internet traffic leaves from; off,
    the sites reach each other and nothing else. We refuse it, with the reason, on another
    kind of network.

    Args:
        network_id (UUID):
        idempotency_key (str | Unset):
        body (UpdateDataNetworkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateDataNetworkResponse200
     """


    return sync_detailed(
        network_id=network_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    network_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateDataNetworkBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateDataNetworkResponse200]:
    """ Update a Private Network (Not available yet)

     >**Required Scope(s):** data:update

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Renames the network, or sets your own reference and metadata on it. A
    field you leave out is left alone. A removed network answers `422`.

    On a routed network (not available yet), `breakout` switches its
    internet breakout on or off. On, the network gets one public address
    (`breakoutIp`), which every site's internet traffic leaves from; off,
    the sites reach each other and nothing else. We refuse it, with the reason, on another
    kind of network.

    Args:
        network_id (UUID):
        idempotency_key (str | Unset):
        body (UpdateDataNetworkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateDataNetworkResponse200]
     """


    kwargs = _get_kwargs(
        network_id=network_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    network_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateDataNetworkBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateDataNetworkResponse200 | None:
    """ Update a Private Network (Not available yet)

     >**Required Scope(s):** data:update

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Renames the network, or sets your own reference and metadata on it. A
    field you leave out is left alone. A removed network answers `422`.

    On a routed network (not available yet), `breakout` switches its
    internet breakout on or off. On, the network gets one public address
    (`breakoutIp`), which every site's internet traffic leaves from; off,
    the sites reach each other and nothing else. We refuse it, with the reason, on another
    kind of network.

    Args:
        network_id (UUID):
        idempotency_key (str | Unset):
        body (UpdateDataNetworkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateDataNetworkResponse200
     """


    return (await asyncio_detailed(
        network_id=network_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
