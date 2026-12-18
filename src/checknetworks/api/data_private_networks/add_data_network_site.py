from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_data_network_site_body import AddDataNetworkSiteBody
from ...models.add_data_network_site_response_201 import AddDataNetworkSiteResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    network_id: UUID,
    *,
    body: AddDataNetworkSiteBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/networks/{network_id}/sites".format(network_id=quote(str(network_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AddDataNetworkSiteResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = AddDataNetworkSiteResponse201.from_dict(response.json())



        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AddDataNetworkSiteResponse201 | Error]:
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
    body: AddDataNetworkSiteBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddDataNetworkSiteResponse201 | Error]:
    """ Add a Site (Not available yet)

     >**Required Scope(s):** data:update

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Adds a site to the network: one of your data services (`serviceId`), or
    a tag on one of your interconnects (`interconnectId` and `tag`). Our
    network applies it within a few minutes; the site's `pathState` says
    when, and `privateNetwork.siteChanged` is sent.

    We refuse, with the reason, a site that:
      - **Is a service not delivered to a network.** A service on the
        internet, or handed off on an interconnect, moves first: change its
        delivery with `POST /data/services/{ref}/delivery`.
      - **Is already a site** of this or another network, or is cancelled.
      - **Is another end user's service**, on an end user's network.
      - **Uses a tag** your interconnect already uses or reserves; check one
        with `GET /data/interconnects/{interconnectId}/tags/{tag}`.
      - **Is a port in another state** than the network's own, until a
        private link joins the two.
      - **Is one too many**: a third site on a two-site link, or past 50.

    A routed network's site (not available yet) also needs its
    `addressing`, and we refuse a subnet or route that overlaps another site
    of the network, or that is not private IPv4.

    Args:
        network_id (UUID):
        idempotency_key (str | Unset):
        body (AddDataNetworkSiteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddDataNetworkSiteResponse201 | Error]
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
    body: AddDataNetworkSiteBody,
    idempotency_key: str | Unset = UNSET,

) -> AddDataNetworkSiteResponse201 | Error | None:
    """ Add a Site (Not available yet)

     >**Required Scope(s):** data:update

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Adds a site to the network: one of your data services (`serviceId`), or
    a tag on one of your interconnects (`interconnectId` and `tag`). Our
    network applies it within a few minutes; the site's `pathState` says
    when, and `privateNetwork.siteChanged` is sent.

    We refuse, with the reason, a site that:
      - **Is a service not delivered to a network.** A service on the
        internet, or handed off on an interconnect, moves first: change its
        delivery with `POST /data/services/{ref}/delivery`.
      - **Is already a site** of this or another network, or is cancelled.
      - **Is another end user's service**, on an end user's network.
      - **Uses a tag** your interconnect already uses or reserves; check one
        with `GET /data/interconnects/{interconnectId}/tags/{tag}`.
      - **Is a port in another state** than the network's own, until a
        private link joins the two.
      - **Is one too many**: a third site on a two-site link, or past 50.

    A routed network's site (not available yet) also needs its
    `addressing`, and we refuse a subnet or route that overlaps another site
    of the network, or that is not private IPv4.

    Args:
        network_id (UUID):
        idempotency_key (str | Unset):
        body (AddDataNetworkSiteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddDataNetworkSiteResponse201 | Error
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
    body: AddDataNetworkSiteBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddDataNetworkSiteResponse201 | Error]:
    """ Add a Site (Not available yet)

     >**Required Scope(s):** data:update

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Adds a site to the network: one of your data services (`serviceId`), or
    a tag on one of your interconnects (`interconnectId` and `tag`). Our
    network applies it within a few minutes; the site's `pathState` says
    when, and `privateNetwork.siteChanged` is sent.

    We refuse, with the reason, a site that:
      - **Is a service not delivered to a network.** A service on the
        internet, or handed off on an interconnect, moves first: change its
        delivery with `POST /data/services/{ref}/delivery`.
      - **Is already a site** of this or another network, or is cancelled.
      - **Is another end user's service**, on an end user's network.
      - **Uses a tag** your interconnect already uses or reserves; check one
        with `GET /data/interconnects/{interconnectId}/tags/{tag}`.
      - **Is a port in another state** than the network's own, until a
        private link joins the two.
      - **Is one too many**: a third site on a two-site link, or past 50.

    A routed network's site (not available yet) also needs its
    `addressing`, and we refuse a subnet or route that overlaps another site
    of the network, or that is not private IPv4.

    Args:
        network_id (UUID):
        idempotency_key (str | Unset):
        body (AddDataNetworkSiteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddDataNetworkSiteResponse201 | Error]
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
    body: AddDataNetworkSiteBody,
    idempotency_key: str | Unset = UNSET,

) -> AddDataNetworkSiteResponse201 | Error | None:
    """ Add a Site (Not available yet)

     >**Required Scope(s):** data:update

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Adds a site to the network: one of your data services (`serviceId`), or
    a tag on one of your interconnects (`interconnectId` and `tag`). Our
    network applies it within a few minutes; the site's `pathState` says
    when, and `privateNetwork.siteChanged` is sent.

    We refuse, with the reason, a site that:
      - **Is a service not delivered to a network.** A service on the
        internet, or handed off on an interconnect, moves first: change its
        delivery with `POST /data/services/{ref}/delivery`.
      - **Is already a site** of this or another network, or is cancelled.
      - **Is another end user's service**, on an end user's network.
      - **Uses a tag** your interconnect already uses or reserves; check one
        with `GET /data/interconnects/{interconnectId}/tags/{tag}`.
      - **Is a port in another state** than the network's own, until a
        private link joins the two.
      - **Is one too many**: a third site on a two-site link, or past 50.

    A routed network's site (not available yet) also needs its
    `addressing`, and we refuse a subnet or route that overlaps another site
    of the network, or that is not private IPv4.

    Args:
        network_id (UUID):
        idempotency_key (str | Unset):
        body (AddDataNetworkSiteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddDataNetworkSiteResponse201 | Error
     """


    return (await asyncio_detailed(
        network_id=network_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
