from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.data_service_ipv_4_result import DataServiceIpv4Result
from ...models.error import Error
from ...models.post_data_service_ipv_4_body import PostDataServiceIpv4Body
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    body: PostDataServiceIpv4Body,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/services/{ref}/ipv4".format(ref=quote(str(ref), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DataServiceIpv4Result | Error | None:
    if response.status_code == 200:
        response_200 = DataServiceIpv4Result.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = DataServiceIpv4Result.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[DataServiceIpv4Result | Error]:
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
    body: PostDataServiceIpv4Body,
    idempotency_key: str | Unset = UNSET,

) -> Response[DataServiceIpv4Result | Error]:
    """ Change a Service's IPv4 Type

     Changes the IPv4 address type of a live service on our network, as the
    portal's buttons do. There are three types:

    - `cgnat`: a shared address behind carrier-grade NAT. Nothing can
      connect in. Free, and what a new service gets unless its order asks
      for another.
    - `dynamic`: a public address of its own, which can change when the
      session reconnects. Free, but we approve it first.
    - `static`: a public address that stays, with the Static IPv4 charge.

    A change to `cgnat` or `static` happens now. A change to or from
    `cgnat` gives the service an address of the new type, and the live
    session reconnects with it. Between `dynamic` and `static` the address
    and the session stay. Static starts its charge today. Leaving static
    stops it today, removes every routed IPv4 block and its charge too, and
    withdraws a routed IPv4 request still waiting for our approval.

    A change to `dynamic` answers `pending`: it waits for our approval, and
    the service keeps its type until then. Once we approve it a `cgnat`
    service takes its new address and reconnects; a `static` one keeps its
    address. If we decline, `ipv4Request` on
    the service gives our reason. The `data.ipv4.approved` and
    `data.ipv4.declined` webhooks report the decision. Asking for another
    type while it waits withdraws the ask.

    **Where the network gives the address** (a layer 3 service bought from
    the network), the same call adds or removes a static address, and we
    apply it for you. It can take up to one business day. `static` adds
    one and `dynamic` removes it; `cgnat` is not offered. The answer is
    `202` with `status` `pending` and the request in `ipv4Request`. Asking
    again while it waits answers the same request and opens no second one.
    Asking the other way while it waits answers `409` `conflict`. The
    Static IPv4 charge starts on the day the address is added, and stops
    from the day you ask to remove it. When it is done, `ipv4Request` is
    `approved`, an added address is in `ipAddress`, and `data.ipv4.approved`
    is sent. If we can't do it, it is `declined` with our reason, and
    `data.ipv4.declined` is sent. `ipv4StaticOffered` on the service says
    whether it can take a static address at all.

    `422` with `ipv4_type_not_changeable` means the service is not live, or
    the type is not offered on it: `cgnat` where the network gives the
    address. `409` with `ip_pool_missing` or `ip_pool_exhausted` means we
    have no address of that type free for it just now, and nothing changed.
    Contact support.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceIpv4Body):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataServiceIpv4Result | Error]
     """


    kwargs = _get_kwargs(
        ref=ref,
body=body,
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
    body: PostDataServiceIpv4Body,
    idempotency_key: str | Unset = UNSET,

) -> DataServiceIpv4Result | Error | None:
    """ Change a Service's IPv4 Type

     Changes the IPv4 address type of a live service on our network, as the
    portal's buttons do. There are three types:

    - `cgnat`: a shared address behind carrier-grade NAT. Nothing can
      connect in. Free, and what a new service gets unless its order asks
      for another.
    - `dynamic`: a public address of its own, which can change when the
      session reconnects. Free, but we approve it first.
    - `static`: a public address that stays, with the Static IPv4 charge.

    A change to `cgnat` or `static` happens now. A change to or from
    `cgnat` gives the service an address of the new type, and the live
    session reconnects with it. Between `dynamic` and `static` the address
    and the session stay. Static starts its charge today. Leaving static
    stops it today, removes every routed IPv4 block and its charge too, and
    withdraws a routed IPv4 request still waiting for our approval.

    A change to `dynamic` answers `pending`: it waits for our approval, and
    the service keeps its type until then. Once we approve it a `cgnat`
    service takes its new address and reconnects; a `static` one keeps its
    address. If we decline, `ipv4Request` on
    the service gives our reason. The `data.ipv4.approved` and
    `data.ipv4.declined` webhooks report the decision. Asking for another
    type while it waits withdraws the ask.

    **Where the network gives the address** (a layer 3 service bought from
    the network), the same call adds or removes a static address, and we
    apply it for you. It can take up to one business day. `static` adds
    one and `dynamic` removes it; `cgnat` is not offered. The answer is
    `202` with `status` `pending` and the request in `ipv4Request`. Asking
    again while it waits answers the same request and opens no second one.
    Asking the other way while it waits answers `409` `conflict`. The
    Static IPv4 charge starts on the day the address is added, and stops
    from the day you ask to remove it. When it is done, `ipv4Request` is
    `approved`, an added address is in `ipAddress`, and `data.ipv4.approved`
    is sent. If we can't do it, it is `declined` with our reason, and
    `data.ipv4.declined` is sent. `ipv4StaticOffered` on the service says
    whether it can take a static address at all.

    `422` with `ipv4_type_not_changeable` means the service is not live, or
    the type is not offered on it: `cgnat` where the network gives the
    address. `409` with `ip_pool_missing` or `ip_pool_exhausted` means we
    have no address of that type free for it just now, and nothing changed.
    Contact support.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceIpv4Body):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataServiceIpv4Result | Error
     """


    return sync_detailed(
        ref=ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PostDataServiceIpv4Body,
    idempotency_key: str | Unset = UNSET,

) -> Response[DataServiceIpv4Result | Error]:
    """ Change a Service's IPv4 Type

     Changes the IPv4 address type of a live service on our network, as the
    portal's buttons do. There are three types:

    - `cgnat`: a shared address behind carrier-grade NAT. Nothing can
      connect in. Free, and what a new service gets unless its order asks
      for another.
    - `dynamic`: a public address of its own, which can change when the
      session reconnects. Free, but we approve it first.
    - `static`: a public address that stays, with the Static IPv4 charge.

    A change to `cgnat` or `static` happens now. A change to or from
    `cgnat` gives the service an address of the new type, and the live
    session reconnects with it. Between `dynamic` and `static` the address
    and the session stay. Static starts its charge today. Leaving static
    stops it today, removes every routed IPv4 block and its charge too, and
    withdraws a routed IPv4 request still waiting for our approval.

    A change to `dynamic` answers `pending`: it waits for our approval, and
    the service keeps its type until then. Once we approve it a `cgnat`
    service takes its new address and reconnects; a `static` one keeps its
    address. If we decline, `ipv4Request` on
    the service gives our reason. The `data.ipv4.approved` and
    `data.ipv4.declined` webhooks report the decision. Asking for another
    type while it waits withdraws the ask.

    **Where the network gives the address** (a layer 3 service bought from
    the network), the same call adds or removes a static address, and we
    apply it for you. It can take up to one business day. `static` adds
    one and `dynamic` removes it; `cgnat` is not offered. The answer is
    `202` with `status` `pending` and the request in `ipv4Request`. Asking
    again while it waits answers the same request and opens no second one.
    Asking the other way while it waits answers `409` `conflict`. The
    Static IPv4 charge starts on the day the address is added, and stops
    from the day you ask to remove it. When it is done, `ipv4Request` is
    `approved`, an added address is in `ipAddress`, and `data.ipv4.approved`
    is sent. If we can't do it, it is `declined` with our reason, and
    `data.ipv4.declined` is sent. `ipv4StaticOffered` on the service says
    whether it can take a static address at all.

    `422` with `ipv4_type_not_changeable` means the service is not live, or
    the type is not offered on it: `cgnat` where the network gives the
    address. `409` with `ip_pool_missing` or `ip_pool_exhausted` means we
    have no address of that type free for it just now, and nothing changed.
    Contact support.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceIpv4Body):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataServiceIpv4Result | Error]
     """


    kwargs = _get_kwargs(
        ref=ref,
body=body,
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
    body: PostDataServiceIpv4Body,
    idempotency_key: str | Unset = UNSET,

) -> DataServiceIpv4Result | Error | None:
    """ Change a Service's IPv4 Type

     Changes the IPv4 address type of a live service on our network, as the
    portal's buttons do. There are three types:

    - `cgnat`: a shared address behind carrier-grade NAT. Nothing can
      connect in. Free, and what a new service gets unless its order asks
      for another.
    - `dynamic`: a public address of its own, which can change when the
      session reconnects. Free, but we approve it first.
    - `static`: a public address that stays, with the Static IPv4 charge.

    A change to `cgnat` or `static` happens now. A change to or from
    `cgnat` gives the service an address of the new type, and the live
    session reconnects with it. Between `dynamic` and `static` the address
    and the session stay. Static starts its charge today. Leaving static
    stops it today, removes every routed IPv4 block and its charge too, and
    withdraws a routed IPv4 request still waiting for our approval.

    A change to `dynamic` answers `pending`: it waits for our approval, and
    the service keeps its type until then. Once we approve it a `cgnat`
    service takes its new address and reconnects; a `static` one keeps its
    address. If we decline, `ipv4Request` on
    the service gives our reason. The `data.ipv4.approved` and
    `data.ipv4.declined` webhooks report the decision. Asking for another
    type while it waits withdraws the ask.

    **Where the network gives the address** (a layer 3 service bought from
    the network), the same call adds or removes a static address, and we
    apply it for you. It can take up to one business day. `static` adds
    one and `dynamic` removes it; `cgnat` is not offered. The answer is
    `202` with `status` `pending` and the request in `ipv4Request`. Asking
    again while it waits answers the same request and opens no second one.
    Asking the other way while it waits answers `409` `conflict`. The
    Static IPv4 charge starts on the day the address is added, and stops
    from the day you ask to remove it. When it is done, `ipv4Request` is
    `approved`, an added address is in `ipAddress`, and `data.ipv4.approved`
    is sent. If we can't do it, it is `declined` with our reason, and
    `data.ipv4.declined` is sent. `ipv4StaticOffered` on the service says
    whether it can take a static address at all.

    `422` with `ipv4_type_not_changeable` means the service is not live, or
    the type is not offered on it: `cgnat` where the network gives the
    address. `409` with `ip_pool_missing` or `ip_pool_exhausted` means we
    have no address of that type free for it just now, and nothing changed.
    Contact support.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceIpv4Body):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataServiceIpv4Result | Error
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
