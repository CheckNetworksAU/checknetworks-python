from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.patch_update_btd_mounting_body import PatchUpdateBtdMountingBody
from ...models.patch_update_btd_mounting_response_202 import PatchUpdateBtdMountingResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PatchUpdateBtdMountingBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/nbn/orders/update_btd_mounting",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PatchUpdateBtdMountingResponse202 | None:
    if response.status_code == 202:
        response_202 = PatchUpdateBtdMountingResponse202.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PatchUpdateBtdMountingResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PatchUpdateBtdMountingBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchUpdateBtdMountingResponse202]:
    """ Update the BTD Mounting option for an EE Product Connect Order

     >**Required Scope(s):** data:update

    Asks to change how the BTD of one of your Enterprise Ethernet orders is
    mounted (`Rack` or `Wall`), and the version of the BTD device to be
    mounted. **Our staff handle it by hand: nothing changes at once.** The
    answer is `202` with the order, whose `btdMountingChange` is the
    request, `Pending`.

    A change is accepted while the order is still with us: `state`
    `submitted` or `accepted`. Once we have placed the order with the carrier
    (`placed`), or it has closed, it is refused with `409` and the reason.

    When our staff have made the change, the order's `mounting` and
    `btdDeviceVersion` are the ones you asked for, its `btdMountingChange` is
    `Done`, and `order.btdMountingChanged` is sent. If they can't, it is
    `Refused` with their reason in `reason`, and
    `order.btdMountingChangeRefused` is sent. Your technical contact (or
    your primary contact, where you have none) is emailed either way.

    One change waits per order. Asking again for the same mounting and
    device version while it waits answers the same request. Asking for a
    different one answers `409` until the first is done or refused.

    `orderId` is the order's id, as `POST /nbn/enterprise-ethernet/orders`
    gives it. Another account's order answers `404`, as a missing one does.
    It never reaches the carrier, so it does not count toward the
    carrier-reaching writes' limit.

    Args:
        idempotency_key (str | Unset):
        body (PatchUpdateBtdMountingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchUpdateBtdMountingResponse202]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: PatchUpdateBtdMountingBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchUpdateBtdMountingResponse202 | None:
    """ Update the BTD Mounting option for an EE Product Connect Order

     >**Required Scope(s):** data:update

    Asks to change how the BTD of one of your Enterprise Ethernet orders is
    mounted (`Rack` or `Wall`), and the version of the BTD device to be
    mounted. **Our staff handle it by hand: nothing changes at once.** The
    answer is `202` with the order, whose `btdMountingChange` is the
    request, `Pending`.

    A change is accepted while the order is still with us: `state`
    `submitted` or `accepted`. Once we have placed the order with the carrier
    (`placed`), or it has closed, it is refused with `409` and the reason.

    When our staff have made the change, the order's `mounting` and
    `btdDeviceVersion` are the ones you asked for, its `btdMountingChange` is
    `Done`, and `order.btdMountingChanged` is sent. If they can't, it is
    `Refused` with their reason in `reason`, and
    `order.btdMountingChangeRefused` is sent. Your technical contact (or
    your primary contact, where you have none) is emailed either way.

    One change waits per order. Asking again for the same mounting and
    device version while it waits answers the same request. Asking for a
    different one answers `409` until the first is done or refused.

    `orderId` is the order's id, as `POST /nbn/enterprise-ethernet/orders`
    gives it. Another account's order answers `404`, as a missing one does.
    It never reaches the carrier, so it does not count toward the
    carrier-reaching writes' limit.

    Args:
        idempotency_key (str | Unset):
        body (PatchUpdateBtdMountingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchUpdateBtdMountingResponse202
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PatchUpdateBtdMountingBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchUpdateBtdMountingResponse202]:
    """ Update the BTD Mounting option for an EE Product Connect Order

     >**Required Scope(s):** data:update

    Asks to change how the BTD of one of your Enterprise Ethernet orders is
    mounted (`Rack` or `Wall`), and the version of the BTD device to be
    mounted. **Our staff handle it by hand: nothing changes at once.** The
    answer is `202` with the order, whose `btdMountingChange` is the
    request, `Pending`.

    A change is accepted while the order is still with us: `state`
    `submitted` or `accepted`. Once we have placed the order with the carrier
    (`placed`), or it has closed, it is refused with `409` and the reason.

    When our staff have made the change, the order's `mounting` and
    `btdDeviceVersion` are the ones you asked for, its `btdMountingChange` is
    `Done`, and `order.btdMountingChanged` is sent. If they can't, it is
    `Refused` with their reason in `reason`, and
    `order.btdMountingChangeRefused` is sent. Your technical contact (or
    your primary contact, where you have none) is emailed either way.

    One change waits per order. Asking again for the same mounting and
    device version while it waits answers the same request. Asking for a
    different one answers `409` until the first is done or refused.

    `orderId` is the order's id, as `POST /nbn/enterprise-ethernet/orders`
    gives it. Another account's order answers `404`, as a missing one does.
    It never reaches the carrier, so it does not count toward the
    carrier-reaching writes' limit.

    Args:
        idempotency_key (str | Unset):
        body (PatchUpdateBtdMountingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchUpdateBtdMountingResponse202]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PatchUpdateBtdMountingBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchUpdateBtdMountingResponse202 | None:
    """ Update the BTD Mounting option for an EE Product Connect Order

     >**Required Scope(s):** data:update

    Asks to change how the BTD of one of your Enterprise Ethernet orders is
    mounted (`Rack` or `Wall`), and the version of the BTD device to be
    mounted. **Our staff handle it by hand: nothing changes at once.** The
    answer is `202` with the order, whose `btdMountingChange` is the
    request, `Pending`.

    A change is accepted while the order is still with us: `state`
    `submitted` or `accepted`. Once we have placed the order with the carrier
    (`placed`), or it has closed, it is refused with `409` and the reason.

    When our staff have made the change, the order's `mounting` and
    `btdDeviceVersion` are the ones you asked for, its `btdMountingChange` is
    `Done`, and `order.btdMountingChanged` is sent. If they can't, it is
    `Refused` with their reason in `reason`, and
    `order.btdMountingChangeRefused` is sent. Your technical contact (or
    your primary contact, where you have none) is emailed either way.

    One change waits per order. Asking again for the same mounting and
    device version while it waits answers the same request. Asking for a
    different one answers `409` until the first is done or refused.

    `orderId` is the order's id, as `POST /nbn/enterprise-ethernet/orders`
    gives it. Another account's order answers `404`, as a missing one does.
    It never reaches the carrier, so it does not count toward the
    carrier-reaching writes' limit.

    Args:
        idempotency_key (str | Unset):
        body (PatchUpdateBtdMountingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchUpdateBtdMountingResponse202
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
