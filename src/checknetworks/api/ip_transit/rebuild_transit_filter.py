from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.rebuild_transit_filter_response_202 import RebuildTransitFilterResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    service_number: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/transit/services/{service_number}/filter-rebuild".format(service_number=quote(str(service_number), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RebuildTransitFilterResponse202 | None:
    if response.status_code == 202:
        response_202 = RebuildTransitFilterResponse202.from_dict(response.json())



        return response_202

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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | RebuildTransitFilterResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    service_number: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RebuildTransitFilterResponse202]:
    """ Rebuild the Route Filter

     >**Required Scope(s):** transit:update

    Rebuilds the route filter on a BGP service's session now, from the
    routing registry (IRR) and RPKI, as the portal's **Rebuild My Filter**.
    Ask after you add a route object or change your AS-SET, rather than
    waiting for our next update. The rebuild takes a minute or two: read it
    back with `GET` to see when it has finished.

    Once per service every 15 minutes. Asked again sooner, the answer is
    `429` with `Retry-After`, and nothing runs. A static service, or one that
    is not live, has no filter to rebuild and answers `409`.

    Args:
        service_number (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RebuildTransitFilterResponse202]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    service_number: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | RebuildTransitFilterResponse202 | None:
    """ Rebuild the Route Filter

     >**Required Scope(s):** transit:update

    Rebuilds the route filter on a BGP service's session now, from the
    routing registry (IRR) and RPKI, as the portal's **Rebuild My Filter**.
    Ask after you add a route object or change your AS-SET, rather than
    waiting for our next update. The rebuild takes a minute or two: read it
    back with `GET` to see when it has finished.

    Once per service every 15 minutes. Asked again sooner, the answer is
    `429` with `Retry-After`, and nothing runs. A static service, or one that
    is not live, has no filter to rebuild and answers `409`.

    Args:
        service_number (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RebuildTransitFilterResponse202
     """


    return sync_detailed(
        service_number=service_number,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    service_number: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RebuildTransitFilterResponse202]:
    """ Rebuild the Route Filter

     >**Required Scope(s):** transit:update

    Rebuilds the route filter on a BGP service's session now, from the
    routing registry (IRR) and RPKI, as the portal's **Rebuild My Filter**.
    Ask after you add a route object or change your AS-SET, rather than
    waiting for our next update. The rebuild takes a minute or two: read it
    back with `GET` to see when it has finished.

    Once per service every 15 minutes. Asked again sooner, the answer is
    `429` with `Retry-After`, and nothing runs. A static service, or one that
    is not live, has no filter to rebuild and answers `409`.

    Args:
        service_number (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RebuildTransitFilterResponse202]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    service_number: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | RebuildTransitFilterResponse202 | None:
    """ Rebuild the Route Filter

     >**Required Scope(s):** transit:update

    Rebuilds the route filter on a BGP service's session now, from the
    routing registry (IRR) and RPKI, as the portal's **Rebuild My Filter**.
    Ask after you add a route object or change your AS-SET, rather than
    waiting for our next update. The rebuild takes a minute or two: read it
    back with `GET` to see when it has finished.

    Once per service every 15 minutes. Asked again sooner, the answer is
    `429` with `Retry-After`, and nothing runs. A static service, or one that
    is not live, has no filter to rebuild and answers `409`.

    Args:
        service_number (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RebuildTransitFilterResponse202
     """


    return (await asyncio_detailed(
        service_number=service_number,
client=client,
idempotency_key=idempotency_key,

    )).parsed
