from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.data_service_ipv_4_result import DataServiceIpv4Result
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    product_id: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/opticomm/product/static_ip/{product_id}".format(product_id=quote(str(product_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DataServiceIpv4Result | Error | None:
    if response.status_code == 202:
        response_202 = DataServiceIpv4Result.from_dict(response.json())



        return response_202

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
    product_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[DataServiceIpv4Result | Error]:
    """ Add or Remove Layer 3 Service Static IP

     >**Required Scope(s):** data:update

    Kept for callers built on Opticomm's own API. Use
    `POST /data/services/{ref}/ipv4` for new work: this call does the same.

    On a Layer 3 service with no static address it asks us to add one; on
    one with a static address it asks us to remove it. We apply it for you,
    which can take up to one business day. Nothing changes at once, and the
    call never toggles the address by itself: asking again while the
    request waits answers the same request, whichever way it goes, so a
    retry after a lost answer never undoes it.

    The answer is `202` with the request, as `POST /data/services/{ref}/ipv4`
    answers it. When it is done, `ipv4Request` on `GET /data/services/{ref}`
    is `approved` and `data.ipv4.approved` is sent; if we can't do it, it is
    `declined` with our reason and `data.ipv4.declined` is sent. The Static
    IPv4 charge starts on the day the address is added, and stops from the
    day you ask to remove it.

    A service that ends on our network answers `422`: change its address
    with `POST /data/services/{ref}/ipv4`, which applies at once. It changes
    the service, so it is a write: it needs an `Idempotency-Key`, and a
    suspended account is refused with `403` `account_suspended`, as on any
    other write. It never reaches Opticomm, so it does not count toward the
    carrier-reaching writes' limit.

    Args:
        product_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataServiceIpv4Result | Error]
     """


    kwargs = _get_kwargs(
        product_id=product_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    product_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> DataServiceIpv4Result | Error | None:
    """ Add or Remove Layer 3 Service Static IP

     >**Required Scope(s):** data:update

    Kept for callers built on Opticomm's own API. Use
    `POST /data/services/{ref}/ipv4` for new work: this call does the same.

    On a Layer 3 service with no static address it asks us to add one; on
    one with a static address it asks us to remove it. We apply it for you,
    which can take up to one business day. Nothing changes at once, and the
    call never toggles the address by itself: asking again while the
    request waits answers the same request, whichever way it goes, so a
    retry after a lost answer never undoes it.

    The answer is `202` with the request, as `POST /data/services/{ref}/ipv4`
    answers it. When it is done, `ipv4Request` on `GET /data/services/{ref}`
    is `approved` and `data.ipv4.approved` is sent; if we can't do it, it is
    `declined` with our reason and `data.ipv4.declined` is sent. The Static
    IPv4 charge starts on the day the address is added, and stops from the
    day you ask to remove it.

    A service that ends on our network answers `422`: change its address
    with `POST /data/services/{ref}/ipv4`, which applies at once. It changes
    the service, so it is a write: it needs an `Idempotency-Key`, and a
    suspended account is refused with `403` `account_suspended`, as on any
    other write. It never reaches Opticomm, so it does not count toward the
    carrier-reaching writes' limit.

    Args:
        product_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataServiceIpv4Result | Error
     """


    return sync_detailed(
        product_id=product_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    product_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[DataServiceIpv4Result | Error]:
    """ Add or Remove Layer 3 Service Static IP

     >**Required Scope(s):** data:update

    Kept for callers built on Opticomm's own API. Use
    `POST /data/services/{ref}/ipv4` for new work: this call does the same.

    On a Layer 3 service with no static address it asks us to add one; on
    one with a static address it asks us to remove it. We apply it for you,
    which can take up to one business day. Nothing changes at once, and the
    call never toggles the address by itself: asking again while the
    request waits answers the same request, whichever way it goes, so a
    retry after a lost answer never undoes it.

    The answer is `202` with the request, as `POST /data/services/{ref}/ipv4`
    answers it. When it is done, `ipv4Request` on `GET /data/services/{ref}`
    is `approved` and `data.ipv4.approved` is sent; if we can't do it, it is
    `declined` with our reason and `data.ipv4.declined` is sent. The Static
    IPv4 charge starts on the day the address is added, and stops from the
    day you ask to remove it.

    A service that ends on our network answers `422`: change its address
    with `POST /data/services/{ref}/ipv4`, which applies at once. It changes
    the service, so it is a write: it needs an `Idempotency-Key`, and a
    suspended account is refused with `403` `account_suspended`, as on any
    other write. It never reaches Opticomm, so it does not count toward the
    carrier-reaching writes' limit.

    Args:
        product_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataServiceIpv4Result | Error]
     """


    kwargs = _get_kwargs(
        product_id=product_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    product_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> DataServiceIpv4Result | Error | None:
    """ Add or Remove Layer 3 Service Static IP

     >**Required Scope(s):** data:update

    Kept for callers built on Opticomm's own API. Use
    `POST /data/services/{ref}/ipv4` for new work: this call does the same.

    On a Layer 3 service with no static address it asks us to add one; on
    one with a static address it asks us to remove it. We apply it for you,
    which can take up to one business day. Nothing changes at once, and the
    call never toggles the address by itself: asking again while the
    request waits answers the same request, whichever way it goes, so a
    retry after a lost answer never undoes it.

    The answer is `202` with the request, as `POST /data/services/{ref}/ipv4`
    answers it. When it is done, `ipv4Request` on `GET /data/services/{ref}`
    is `approved` and `data.ipv4.approved` is sent; if we can't do it, it is
    `declined` with our reason and `data.ipv4.declined` is sent. The Static
    IPv4 charge starts on the day the address is added, and stops from the
    day you ask to remove it.

    A service that ends on our network answers `422`: change its address
    with `POST /data/services/{ref}/ipv4`, which applies at once. It changes
    the service, so it is a write: it needs an `Idempotency-Key`, and a
    suspended account is refused with `403` `account_suspended`, as on any
    other write. It never reaches Opticomm, so it does not count toward the
    carrier-reaching writes' limit.

    Args:
        product_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataServiceIpv4Result | Error
     """


    return (await asyncio_detailed(
        product_id=product_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
