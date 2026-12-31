from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_data_network_site_backup_body import AddDataNetworkSiteBackupBody
from ...models.add_data_network_site_backup_response_201 import AddDataNetworkSiteBackupResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    network_id: UUID,
    site_id: UUID,
    *,
    body: AddDataNetworkSiteBackupBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/networks/{network_id}/sites/{site_id}/backup".format(network_id=quote(str(network_id), safe=""),site_id=quote(str(site_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AddDataNetworkSiteBackupResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = AddDataNetworkSiteBackupResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AddDataNetworkSiteBackupResponse201 | Error]:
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
    body: AddDataNetworkSiteBackupBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddDataNetworkSiteBackupResponse201 | Error]:
    """ Add a Backup Service to a Site (Not available yet)

     >**Required Scope(s):** data:update

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Gives a site a backup service: a second of your data services at the
    same address as the site's own, delivered to a network and in no
    network. Our network asks the check address, your router or switch at
    the site, through both services every second. When the site's own
    service stops reaching it, the site moves to the backup within 10
    seconds, and it moves back once its own service has answered for about
    10 seconds. Nothing is sent when it moves.

    The backup is returned as a site of its own, with `backupOf` naming the
    site it backs up; the site then names it in `backupSiteId`. It is no
    site of the network's `maxSites`. It is cut and restored with its site
    (cutting the backup alone is refused) and leaves the network with it;
    `DELETE /data/networks/{networkId}/sites/{siteId}` on the backup removes
    only the backup. A site has at most one backup, and a data-centre port
    site has none. Sends `privateNetwork.siteChanged` for the backup.

    Args:
        network_id (UUID):
        site_id (UUID):
        idempotency_key (str | Unset):
        body (AddDataNetworkSiteBackupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddDataNetworkSiteBackupResponse201 | Error]
     """


    kwargs = _get_kwargs(
        network_id=network_id,
site_id=site_id,
body=body,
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
    body: AddDataNetworkSiteBackupBody,
    idempotency_key: str | Unset = UNSET,

) -> AddDataNetworkSiteBackupResponse201 | Error | None:
    """ Add a Backup Service to a Site (Not available yet)

     >**Required Scope(s):** data:update

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Gives a site a backup service: a second of your data services at the
    same address as the site's own, delivered to a network and in no
    network. Our network asks the check address, your router or switch at
    the site, through both services every second. When the site's own
    service stops reaching it, the site moves to the backup within 10
    seconds, and it moves back once its own service has answered for about
    10 seconds. Nothing is sent when it moves.

    The backup is returned as a site of its own, with `backupOf` naming the
    site it backs up; the site then names it in `backupSiteId`. It is no
    site of the network's `maxSites`. It is cut and restored with its site
    (cutting the backup alone is refused) and leaves the network with it;
    `DELETE /data/networks/{networkId}/sites/{siteId}` on the backup removes
    only the backup. A site has at most one backup, and a data-centre port
    site has none. Sends `privateNetwork.siteChanged` for the backup.

    Args:
        network_id (UUID):
        site_id (UUID):
        idempotency_key (str | Unset):
        body (AddDataNetworkSiteBackupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddDataNetworkSiteBackupResponse201 | Error
     """


    return sync_detailed(
        network_id=network_id,
site_id=site_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    network_id: UUID,
    site_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AddDataNetworkSiteBackupBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddDataNetworkSiteBackupResponse201 | Error]:
    """ Add a Backup Service to a Site (Not available yet)

     >**Required Scope(s):** data:update

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Gives a site a backup service: a second of your data services at the
    same address as the site's own, delivered to a network and in no
    network. Our network asks the check address, your router or switch at
    the site, through both services every second. When the site's own
    service stops reaching it, the site moves to the backup within 10
    seconds, and it moves back once its own service has answered for about
    10 seconds. Nothing is sent when it moves.

    The backup is returned as a site of its own, with `backupOf` naming the
    site it backs up; the site then names it in `backupSiteId`. It is no
    site of the network's `maxSites`. It is cut and restored with its site
    (cutting the backup alone is refused) and leaves the network with it;
    `DELETE /data/networks/{networkId}/sites/{siteId}` on the backup removes
    only the backup. A site has at most one backup, and a data-centre port
    site has none. Sends `privateNetwork.siteChanged` for the backup.

    Args:
        network_id (UUID):
        site_id (UUID):
        idempotency_key (str | Unset):
        body (AddDataNetworkSiteBackupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddDataNetworkSiteBackupResponse201 | Error]
     """


    kwargs = _get_kwargs(
        network_id=network_id,
site_id=site_id,
body=body,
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
    body: AddDataNetworkSiteBackupBody,
    idempotency_key: str | Unset = UNSET,

) -> AddDataNetworkSiteBackupResponse201 | Error | None:
    """ Add a Backup Service to a Site (Not available yet)

     >**Required Scope(s):** data:update

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Gives a site a backup service: a second of your data services at the
    same address as the site's own, delivered to a network and in no
    network. Our network asks the check address, your router or switch at
    the site, through both services every second. When the site's own
    service stops reaching it, the site moves to the backup within 10
    seconds, and it moves back once its own service has answered for about
    10 seconds. Nothing is sent when it moves.

    The backup is returned as a site of its own, with `backupOf` naming the
    site it backs up; the site then names it in `backupSiteId`. It is no
    site of the network's `maxSites`. It is cut and restored with its site
    (cutting the backup alone is refused) and leaves the network with it;
    `DELETE /data/networks/{networkId}/sites/{siteId}` on the backup removes
    only the backup. A site has at most one backup, and a data-centre port
    site has none. Sends `privateNetwork.siteChanged` for the backup.

    Args:
        network_id (UUID):
        site_id (UUID):
        idempotency_key (str | Unset):
        body (AddDataNetworkSiteBackupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddDataNetworkSiteBackupResponse201 | Error
     """


    return (await asyncio_detailed(
        network_id=network_id,
site_id=site_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
