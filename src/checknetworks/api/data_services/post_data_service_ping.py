from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_data_service_ping_response_200 import PostDataServicePingResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/services/{ref}/ping".format(ref=quote(str(ref), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostDataServicePingResponse200 | None:
    if response.status_code == 200:
        response_200 = PostDataServicePingResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostDataServicePingResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataServicePingResponse200]:
    """ Ping a Service From Our Network

     Sends five pings from our network to the address the service's router
    has now, and answers with the output. You send no address: the
    service's session decides it. It works for a live service that signs in
    to our network. It takes about five seconds, and at most 20.

    `200` holds the output, whether or not the router answered. `0% packet
    loss` means our network reaches the router, so a fault is past it. Every
    ping lost while the service is connected means the router is not
    answering. Some routers block ping, so run
    `POST /data/services/{ref}/traceroute` next.

    `409` with `no_live_session` means nothing is connected. `409` with
    `probe_not_possible` means our network cannot test this service: it is
    handed to you at layer 2, it signs in to the carrier's network, or it is
    suspended or not live. Run a carrier line test instead
    (`POST /data/services/{ref}/diagnostics`).

    At most 5 pings and traceroutes per service in 10 minutes, and 60 per
    account in an hour, shared with the portal's buttons. Past either, the
    answer is `429` with `Retry-After`.

    Limit: 30 per minute for the account (carrier write).

    Args:
        ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataServicePingResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataServicePingResponse200 | None:
    """ Ping a Service From Our Network

     Sends five pings from our network to the address the service's router
    has now, and answers with the output. You send no address: the
    service's session decides it. It works for a live service that signs in
    to our network. It takes about five seconds, and at most 20.

    `200` holds the output, whether or not the router answered. `0% packet
    loss` means our network reaches the router, so a fault is past it. Every
    ping lost while the service is connected means the router is not
    answering. Some routers block ping, so run
    `POST /data/services/{ref}/traceroute` next.

    `409` with `no_live_session` means nothing is connected. `409` with
    `probe_not_possible` means our network cannot test this service: it is
    handed to you at layer 2, it signs in to the carrier's network, or it is
    suspended or not live. Run a carrier line test instead
    (`POST /data/services/{ref}/diagnostics`).

    At most 5 pings and traceroutes per service in 10 minutes, and 60 per
    account in an hour, shared with the portal's buttons. Past either, the
    answer is `429` with `Retry-After`.

    Limit: 30 per minute for the account (carrier write).

    Args:
        ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataServicePingResponse200
     """


    return sync_detailed(
        ref=ref,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataServicePingResponse200]:
    """ Ping a Service From Our Network

     Sends five pings from our network to the address the service's router
    has now, and answers with the output. You send no address: the
    service's session decides it. It works for a live service that signs in
    to our network. It takes about five seconds, and at most 20.

    `200` holds the output, whether or not the router answered. `0% packet
    loss` means our network reaches the router, so a fault is past it. Every
    ping lost while the service is connected means the router is not
    answering. Some routers block ping, so run
    `POST /data/services/{ref}/traceroute` next.

    `409` with `no_live_session` means nothing is connected. `409` with
    `probe_not_possible` means our network cannot test this service: it is
    handed to you at layer 2, it signs in to the carrier's network, or it is
    suspended or not live. Run a carrier line test instead
    (`POST /data/services/{ref}/diagnostics`).

    At most 5 pings and traceroutes per service in 10 minutes, and 60 per
    account in an hour, shared with the portal's buttons. Past either, the
    answer is `429` with `Retry-After`.

    Limit: 30 per minute for the account (carrier write).

    Args:
        ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataServicePingResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataServicePingResponse200 | None:
    """ Ping a Service From Our Network

     Sends five pings from our network to the address the service's router
    has now, and answers with the output. You send no address: the
    service's session decides it. It works for a live service that signs in
    to our network. It takes about five seconds, and at most 20.

    `200` holds the output, whether or not the router answered. `0% packet
    loss` means our network reaches the router, so a fault is past it. Every
    ping lost while the service is connected means the router is not
    answering. Some routers block ping, so run
    `POST /data/services/{ref}/traceroute` next.

    `409` with `no_live_session` means nothing is connected. `409` with
    `probe_not_possible` means our network cannot test this service: it is
    handed to you at layer 2, it signs in to the carrier's network, or it is
    suspended or not live. Run a carrier line test instead
    (`POST /data/services/{ref}/diagnostics`).

    At most 5 pings and traceroutes per service in 10 minutes, and 60 per
    account in an hour, shared with the portal's buttons. Past either, the
    answer is `429` with `Retry-After`.

    Limit: 30 per minute for the account (carrier write).

    Args:
        ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataServicePingResponse200
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
idempotency_key=idempotency_key,

    )).parsed
