from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_colocation_order_response_200 import DeleteColocationOrderResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/colocation/orders/{id}".format(id=quote(str(id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DeleteColocationOrderResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = DeleteColocationOrderResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[DeleteColocationOrderResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[DeleteColocationOrderResponse200 | Error]:
    """ Withdraw a colocation order

     >**Required Scope(s):** colocation:delete

    Withdraws one of your colocation orders before we fulfil it, as
    Withdraw Order on the portal's My Colocation page does. Only a
    `submitted` order can be withdrawn. It answers `cancelled`, with
    "Withdrawn by the customer" in its `notes`, and the
    `colocation.orderStatusChanged` event is sent. Nothing is charged.

    An order already `fulfilled` or `cancelled` answers `409`: to end a
    fulfilled order's service, ask to cancel the service with
    `DELETE /colocation/services/{id}`. Another account's order answers
    `404`. If we cannot record the withdrawal just then, the answer is `503`
    and nothing changes. Try again shortly.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteColocationOrderResponse200 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> DeleteColocationOrderResponse200 | Error | None:
    """ Withdraw a colocation order

     >**Required Scope(s):** colocation:delete

    Withdraws one of your colocation orders before we fulfil it, as
    Withdraw Order on the portal's My Colocation page does. Only a
    `submitted` order can be withdrawn. It answers `cancelled`, with
    "Withdrawn by the customer" in its `notes`, and the
    `colocation.orderStatusChanged` event is sent. Nothing is charged.

    An order already `fulfilled` or `cancelled` answers `409`: to end a
    fulfilled order's service, ask to cancel the service with
    `DELETE /colocation/services/{id}`. Another account's order answers
    `404`. If we cannot record the withdrawal just then, the answer is `503`
    and nothing changes. Try again shortly.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteColocationOrderResponse200 | Error
     """


    return sync_detailed(
        id=id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[DeleteColocationOrderResponse200 | Error]:
    """ Withdraw a colocation order

     >**Required Scope(s):** colocation:delete

    Withdraws one of your colocation orders before we fulfil it, as
    Withdraw Order on the portal's My Colocation page does. Only a
    `submitted` order can be withdrawn. It answers `cancelled`, with
    "Withdrawn by the customer" in its `notes`, and the
    `colocation.orderStatusChanged` event is sent. Nothing is charged.

    An order already `fulfilled` or `cancelled` answers `409`: to end a
    fulfilled order's service, ask to cancel the service with
    `DELETE /colocation/services/{id}`. Another account's order answers
    `404`. If we cannot record the withdrawal just then, the answer is `503`
    and nothing changes. Try again shortly.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteColocationOrderResponse200 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> DeleteColocationOrderResponse200 | Error | None:
    """ Withdraw a colocation order

     >**Required Scope(s):** colocation:delete

    Withdraws one of your colocation orders before we fulfil it, as
    Withdraw Order on the portal's My Colocation page does. Only a
    `submitted` order can be withdrawn. It answers `cancelled`, with
    "Withdrawn by the customer" in its `notes`, and the
    `colocation.orderStatusChanged` event is sent. Nothing is charged.

    An order already `fulfilled` or `cancelled` answers `409`: to end a
    fulfilled order's service, ask to cancel the service with
    `DELETE /colocation/services/{id}`. Another account's order answers
    `404`. If we cannot record the withdrawal just then, the answer is `503`
    and nothing changes. Try again shortly.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteColocationOrderResponse200 | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
