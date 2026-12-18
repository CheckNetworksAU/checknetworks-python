from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.cut_data_network_site_response_200 import CutDataNetworkSiteResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    network_id: UUID,
    site_id: UUID,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/networks/{network_id}/sites/{site_id}/cut".format(network_id=quote(str(network_id), safe=""),site_id=quote(str(site_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CutDataNetworkSiteResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = CutDataNetworkSiteResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CutDataNetworkSiteResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    network_id: UUID,
    site_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[CutDataNetworkSiteResponse200 | Error]:
    """ Cut a Site (Not available yet)

     >**Required Scope(s):** data:update

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Stops the site passing traffic, keeping its place in the network. The
    other sites carry on. Restore it with
    `POST /data/networks/{networkId}/sites/{siteId}/restore`. Cutting a cut
    site changes nothing. Sends `privateNetwork.siteChanged`.

    Args:
        network_id (UUID):
        site_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CutDataNetworkSiteResponse200 | Error]
     """


    kwargs = _get_kwargs(
        network_id=network_id,
site_id=site_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    network_id: UUID,
    site_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> CutDataNetworkSiteResponse200 | Error | None:
    """ Cut a Site (Not available yet)

     >**Required Scope(s):** data:update

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Stops the site passing traffic, keeping its place in the network. The
    other sites carry on. Restore it with
    `POST /data/networks/{networkId}/sites/{siteId}/restore`. Cutting a cut
    site changes nothing. Sends `privateNetwork.siteChanged`.

    Args:
        network_id (UUID):
        site_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CutDataNetworkSiteResponse200 | Error
     """


    return sync_detailed(
        network_id=network_id,
site_id=site_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    network_id: UUID,
    site_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[CutDataNetworkSiteResponse200 | Error]:
    """ Cut a Site (Not available yet)

     >**Required Scope(s):** data:update

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Stops the site passing traffic, keeping its place in the network. The
    other sites carry on. Restore it with
    `POST /data/networks/{networkId}/sites/{siteId}/restore`. Cutting a cut
    site changes nothing. Sends `privateNetwork.siteChanged`.

    Args:
        network_id (UUID):
        site_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CutDataNetworkSiteResponse200 | Error]
     """


    kwargs = _get_kwargs(
        network_id=network_id,
site_id=site_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    network_id: UUID,
    site_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> CutDataNetworkSiteResponse200 | Error | None:
    """ Cut a Site (Not available yet)

     >**Required Scope(s):** data:update

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Stops the site passing traffic, keeping its place in the network. The
    other sites carry on. Restore it with
    `POST /data/networks/{networkId}/sites/{siteId}/restore`. Cutting a cut
    site changes nothing. Sends `privateNetwork.siteChanged`.

    Args:
        network_id (UUID):
        site_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CutDataNetworkSiteResponse200 | Error
     """


    return (await asyncio_detailed(
        network_id=network_id,
site_id=site_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
