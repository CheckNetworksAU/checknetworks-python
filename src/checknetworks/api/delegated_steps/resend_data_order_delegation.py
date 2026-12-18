from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.resend_data_order_delegation_response_200 import ResendDataOrderDelegationResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    order_id: str,
    delegation_id: UUID,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/orders/{order_id}/delegations/{delegation_id}/resend".format(order_id=quote(str(order_id), safe=""),delegation_id=quote(str(delegation_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ResendDataOrderDelegationResponse200 | None:
    if response.status_code == 200:
        response_200 = ResendDataOrderDelegationResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ResendDataOrderDelegationResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    order_id: str,
    delegation_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ResendDataOrderDelegationResponse200]:
    """ Resend an Order's Delegated Step

     >**Required Scope(s):** data:update

    Emails the same person a new link, which works for 7 days from now. The
    old link stops working at once, and so does any code sent for it. You
    can resend an expired link. You can't resend a used or cancelled one,
    or one whose step is no longer open. Each of those is a `409`. A resend
    within 5 minutes of the last email, or a sixth in a day, is a `429`
    with `Retry-After`, and sends nothing.

    Args:
        order_id (str):
        delegation_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResendDataOrderDelegationResponse200]
     """


    kwargs = _get_kwargs(
        order_id=order_id,
delegation_id=delegation_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    order_id: str,
    delegation_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | ResendDataOrderDelegationResponse200 | None:
    """ Resend an Order's Delegated Step

     >**Required Scope(s):** data:update

    Emails the same person a new link, which works for 7 days from now. The
    old link stops working at once, and so does any code sent for it. You
    can resend an expired link. You can't resend a used or cancelled one,
    or one whose step is no longer open. Each of those is a `409`. A resend
    within 5 minutes of the last email, or a sixth in a day, is a `429`
    with `Retry-After`, and sends nothing.

    Args:
        order_id (str):
        delegation_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResendDataOrderDelegationResponse200
     """


    return sync_detailed(
        order_id=order_id,
delegation_id=delegation_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    order_id: str,
    delegation_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ResendDataOrderDelegationResponse200]:
    """ Resend an Order's Delegated Step

     >**Required Scope(s):** data:update

    Emails the same person a new link, which works for 7 days from now. The
    old link stops working at once, and so does any code sent for it. You
    can resend an expired link. You can't resend a used or cancelled one,
    or one whose step is no longer open. Each of those is a `409`. A resend
    within 5 minutes of the last email, or a sixth in a day, is a `429`
    with `Retry-After`, and sends nothing.

    Args:
        order_id (str):
        delegation_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResendDataOrderDelegationResponse200]
     """


    kwargs = _get_kwargs(
        order_id=order_id,
delegation_id=delegation_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    order_id: str,
    delegation_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | ResendDataOrderDelegationResponse200 | None:
    """ Resend an Order's Delegated Step

     >**Required Scope(s):** data:update

    Emails the same person a new link, which works for 7 days from now. The
    old link stops working at once, and so does any code sent for it. You
    can resend an expired link. You can't resend a used or cancelled one,
    or one whose step is no longer open. Each of those is a `409`. A resend
    within 5 minutes of the last email, or a sixth in a day, is a `429`
    with `Retry-After`, and sends nothing.

    Args:
        order_id (str):
        delegation_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResendDataOrderDelegationResponse200
     """


    return (await asyncio_detailed(
        order_id=order_id,
delegation_id=delegation_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
