from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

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
        "url": "/account/booked-changes/{id}".format(id=quote(str(id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | None:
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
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

) -> Response[Any | Error]:
    """ Cancel a Booked Change

     >**Required Scope(s):** `data:delete` to cancel a disconnect, `voice:update` to cancel a plan change

    Cancels a booked change before its date, so it does not apply. It can
    cancel a disconnect booked for a later day, and the service stays live and
    billed. It can cancel a trunk plan change booked for the next billing
    cycle, and the trunk keeps its current plan. It is the same cancel as the
    data service's and the trunk's own, `DELETE /trunks/{username}/plan-change`.
    It sends `bookedChange.cancelled`, and for a plan change it also sends
    `trunk.planChangeCancelled`.

    A key without the scope for the kind of change gets `403`. Another
    account's change, and one already applied or cancelled, are `404`, as an
    unknown id is. A disconnect that can no longer be cancelled is `409` with
    the reason.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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

) -> Any | Error | None:
    """ Cancel a Booked Change

     >**Required Scope(s):** `data:delete` to cancel a disconnect, `voice:update` to cancel a plan change

    Cancels a booked change before its date, so it does not apply. It can
    cancel a disconnect booked for a later day, and the service stays live and
    billed. It can cancel a trunk plan change booked for the next billing
    cycle, and the trunk keeps its current plan. It is the same cancel as the
    data service's and the trunk's own, `DELETE /trunks/{username}/plan-change`.
    It sends `bookedChange.cancelled`, and for a plan change it also sends
    `trunk.planChangeCancelled`.

    A key without the scope for the kind of change gets `403`. Another
    account's change, and one already applied or cancelled, are `404`, as an
    unknown id is. A disconnect that can no longer be cancelled is `409` with
    the reason.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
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

) -> Response[Any | Error]:
    """ Cancel a Booked Change

     >**Required Scope(s):** `data:delete` to cancel a disconnect, `voice:update` to cancel a plan change

    Cancels a booked change before its date, so it does not apply. It can
    cancel a disconnect booked for a later day, and the service stays live and
    billed. It can cancel a trunk plan change booked for the next billing
    cycle, and the trunk keeps its current plan. It is the same cancel as the
    data service's and the trunk's own, `DELETE /trunks/{username}/plan-change`.
    It sends `bookedChange.cancelled`, and for a plan change it also sends
    `trunk.planChangeCancelled`.

    A key without the scope for the kind of change gets `403`. Another
    account's change, and one already applied or cancelled, are `404`, as an
    unknown id is. A disconnect that can no longer be cancelled is `409` with
    the reason.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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

) -> Any | Error | None:
    """ Cancel a Booked Change

     >**Required Scope(s):** `data:delete` to cancel a disconnect, `voice:update` to cancel a plan change

    Cancels a booked change before its date, so it does not apply. It can
    cancel a disconnect booked for a later day, and the service stays live and
    billed. It can cancel a trunk plan change booked for the next billing
    cycle, and the trunk keeps its current plan. It is the same cancel as the
    data service's and the trunk's own, `DELETE /trunks/{username}/plan-change`.
    It sends `bookedChange.cancelled`, and for a plan change it also sends
    `trunk.planChangeCancelled`.

    A key without the scope for the kind of change gets `403`. Another
    account's change, and one already applied or cancelled, are `404`, as an
    unknown id is. A disconnect that can no longer be cancelled is `409` with
    the reason.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
