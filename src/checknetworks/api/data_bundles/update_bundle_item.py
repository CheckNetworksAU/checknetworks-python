from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_bundle_item_body import UpdateBundleItemBody
from ...models.update_bundle_item_response_200 import UpdateBundleItemResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    item_id: str,
    *,
    body: UpdateBundleItemBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/bundles/{id}/items/{item_id}".format(id=quote(str(id), safe=""),item_id=quote(str(item_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateBundleItemResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateBundleItemResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateBundleItemResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    item_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateBundleItemBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateBundleItemResponse200]:
    """ Move a bundle item, or set when it starts

     >**Required Scope(s):** data:update

    Puts an item at a place in the bundle with `position`. 1 is first, and a
    position past the end puts it last. Say whether it starts only once
    every item above it has completed with `waitsForPrevious`.

    The first item waits for nothing. Numbers on the bundle's own trunk
    always stay after it and wait for it. A change that breaks either rule
    answers `422` and changes nothing. A bundle that has been submitted
    answers `409`.

    `acceptNewPrice: true` accepts the price a draft data order costs today
    when its `checkoutBlockedReason` is `price_changed`, as the portal's
    Accept New Price does. The draft then checks out at that price, which
    shows as its `price` on the item. It works on a draft still in a
    submitted bundle too, but not on one already checked out, which answers
    `409`. A draft whose price has not risen is left as it is. Send it on
    its own, or with a move.

    Args:
        id (UUID):
        item_id (str):
        idempotency_key (str | Unset):
        body (UpdateBundleItemBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateBundleItemResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
item_id=item_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    item_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateBundleItemBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateBundleItemResponse200 | None:
    """ Move a bundle item, or set when it starts

     >**Required Scope(s):** data:update

    Puts an item at a place in the bundle with `position`. 1 is first, and a
    position past the end puts it last. Say whether it starts only once
    every item above it has completed with `waitsForPrevious`.

    The first item waits for nothing. Numbers on the bundle's own trunk
    always stay after it and wait for it. A change that breaks either rule
    answers `422` and changes nothing. A bundle that has been submitted
    answers `409`.

    `acceptNewPrice: true` accepts the price a draft data order costs today
    when its `checkoutBlockedReason` is `price_changed`, as the portal's
    Accept New Price does. The draft then checks out at that price, which
    shows as its `price` on the item. It works on a draft still in a
    submitted bundle too, but not on one already checked out, which answers
    `409`. A draft whose price has not risen is left as it is. Send it on
    its own, or with a move.

    Args:
        id (UUID):
        item_id (str):
        idempotency_key (str | Unset):
        body (UpdateBundleItemBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateBundleItemResponse200
     """


    return sync_detailed(
        id=id,
item_id=item_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    item_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateBundleItemBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateBundleItemResponse200]:
    """ Move a bundle item, or set when it starts

     >**Required Scope(s):** data:update

    Puts an item at a place in the bundle with `position`. 1 is first, and a
    position past the end puts it last. Say whether it starts only once
    every item above it has completed with `waitsForPrevious`.

    The first item waits for nothing. Numbers on the bundle's own trunk
    always stay after it and wait for it. A change that breaks either rule
    answers `422` and changes nothing. A bundle that has been submitted
    answers `409`.

    `acceptNewPrice: true` accepts the price a draft data order costs today
    when its `checkoutBlockedReason` is `price_changed`, as the portal's
    Accept New Price does. The draft then checks out at that price, which
    shows as its `price` on the item. It works on a draft still in a
    submitted bundle too, but not on one already checked out, which answers
    `409`. A draft whose price has not risen is left as it is. Send it on
    its own, or with a move.

    Args:
        id (UUID):
        item_id (str):
        idempotency_key (str | Unset):
        body (UpdateBundleItemBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateBundleItemResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
item_id=item_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    item_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateBundleItemBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateBundleItemResponse200 | None:
    """ Move a bundle item, or set when it starts

     >**Required Scope(s):** data:update

    Puts an item at a place in the bundle with `position`. 1 is first, and a
    position past the end puts it last. Say whether it starts only once
    every item above it has completed with `waitsForPrevious`.

    The first item waits for nothing. Numbers on the bundle's own trunk
    always stay after it and wait for it. A change that breaks either rule
    answers `422` and changes nothing. A bundle that has been submitted
    answers `409`.

    `acceptNewPrice: true` accepts the price a draft data order costs today
    when its `checkoutBlockedReason` is `price_changed`, as the portal's
    Accept New Price does. The draft then checks out at that price, which
    shows as its `price` on the item. It works on a draft still in a
    submitted bundle too, but not on one already checked out, which answers
    `409`. A draft whose price has not risen is left as it is. Send it on
    its own, or with a move.

    Args:
        id (UUID):
        item_id (str):
        idempotency_key (str | Unset):
        body (UpdateBundleItemBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateBundleItemResponse200
     """


    return (await asyncio_detailed(
        id=id,
item_id=item_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
