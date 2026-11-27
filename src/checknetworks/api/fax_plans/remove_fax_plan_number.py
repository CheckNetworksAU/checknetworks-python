from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    plan_id: UUID,
    number: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/fax/plans/{plan_id}/numbers/{number}".format(plan_id=quote(str(plan_id), safe=""),number=quote(str(number), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    plan_id: UUID,
    number: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Remove a Number from a Fax Plan

     >**Required Scope(s):** voice:delete

    Takes the number off the plan. It stops sending and receiving faxes: its
    sender addresses are removed and its Fax to Email route is cleared. A fax
    already queued still sends. The plan is charged for the days it held the
    number.

    To change plans without losing the sender addresses and the route, use
    `POST /fax/plans/{planId}/numbers/{number}/move`.

    Args:
        plan_id (UUID):
        number (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        plan_id=plan_id,
number=number,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    plan_id: UUID,
    number: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Remove a Number from a Fax Plan

     >**Required Scope(s):** voice:delete

    Takes the number off the plan. It stops sending and receiving faxes: its
    sender addresses are removed and its Fax to Email route is cleared. A fax
    already queued still sends. The plan is charged for the days it held the
    number.

    To change plans without losing the sender addresses and the route, use
    `POST /fax/plans/{planId}/numbers/{number}/move`.

    Args:
        plan_id (UUID):
        number (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        plan_id=plan_id,
number=number,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    plan_id: UUID,
    number: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Remove a Number from a Fax Plan

     >**Required Scope(s):** voice:delete

    Takes the number off the plan. It stops sending and receiving faxes: its
    sender addresses are removed and its Fax to Email route is cleared. A fax
    already queued still sends. The plan is charged for the days it held the
    number.

    To change plans without losing the sender addresses and the route, use
    `POST /fax/plans/{planId}/numbers/{number}/move`.

    Args:
        plan_id (UUID):
        number (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        plan_id=plan_id,
number=number,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    plan_id: UUID,
    number: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Remove a Number from a Fax Plan

     >**Required Scope(s):** voice:delete

    Takes the number off the plan. It stops sending and receiving faxes: its
    sender addresses are removed and its Fax to Email route is cleared. A fax
    already queued still sends. The plan is charged for the days it held the
    number.

    To change plans without losing the sender addresses and the route, use
    `POST /fax/plans/{planId}/numbers/{number}/move`.

    Args:
        plan_id (UUID):
        number (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        plan_id=plan_id,
number=number,
client=client,
idempotency_key=idempotency_key,

    )).parsed
