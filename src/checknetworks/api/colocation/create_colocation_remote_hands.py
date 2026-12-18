from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_colocation_remote_hands_body import CreateColocationRemoteHandsBody
from ...models.create_colocation_remote_hands_response_201 import CreateColocationRemoteHandsResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: CreateColocationRemoteHandsBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/colocation/services/{id}/remote-hands".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateColocationRemoteHandsResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateColocationRemoteHandsResponse201.from_dict(response.json())



        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateColocationRemoteHandsResponse201 | Error]:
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
    body: CreateColocationRemoteHandsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateColocationRemoteHandsResponse201 | Error]:
    """ Ask for remote hands at a colocation service

     >**Required Scope(s):** colocation:create

    Asks our technicians for work at your rack, as the portal's Remote Hands
    request does. Remote hands is charged per incident, at a price you agree
    before we start.

    The request is a support ticket with the service linked. The call
    answers with the new ticket, which you follow and reply to on
    `/tickets`. It also shows on the portal's Support page.

    When your price books set a rate for remote hands, the answer's
    `priceExGst` is that rate. Send `acceptCharge: true` to accept it for
    this request: the ticket then carries an accepted quote at that rate
    (`GET /tickets/{ticketRef}/quotes`) and we go ahead. Without it, or with
    no rate set, we quote the charge on the ticket first; the
    `ticket.quote.offered` webhook tells you, and you accept or decline it
    there. We never bill more than the amount accepted. `acceptCharge: true`
    with no rate set answers `422`.

    Another account's service answers `404`. A decommissioned service
    answers `409`.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (CreateColocationRemoteHandsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateColocationRemoteHandsResponse201 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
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
    body: CreateColocationRemoteHandsBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateColocationRemoteHandsResponse201 | Error | None:
    """ Ask for remote hands at a colocation service

     >**Required Scope(s):** colocation:create

    Asks our technicians for work at your rack, as the portal's Remote Hands
    request does. Remote hands is charged per incident, at a price you agree
    before we start.

    The request is a support ticket with the service linked. The call
    answers with the new ticket, which you follow and reply to on
    `/tickets`. It also shows on the portal's Support page.

    When your price books set a rate for remote hands, the answer's
    `priceExGst` is that rate. Send `acceptCharge: true` to accept it for
    this request: the ticket then carries an accepted quote at that rate
    (`GET /tickets/{ticketRef}/quotes`) and we go ahead. Without it, or with
    no rate set, we quote the charge on the ticket first; the
    `ticket.quote.offered` webhook tells you, and you accept or decline it
    there. We never bill more than the amount accepted. `acceptCharge: true`
    with no rate set answers `422`.

    Another account's service answers `404`. A decommissioned service
    answers `409`.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (CreateColocationRemoteHandsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateColocationRemoteHandsResponse201 | Error
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateColocationRemoteHandsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateColocationRemoteHandsResponse201 | Error]:
    """ Ask for remote hands at a colocation service

     >**Required Scope(s):** colocation:create

    Asks our technicians for work at your rack, as the portal's Remote Hands
    request does. Remote hands is charged per incident, at a price you agree
    before we start.

    The request is a support ticket with the service linked. The call
    answers with the new ticket, which you follow and reply to on
    `/tickets`. It also shows on the portal's Support page.

    When your price books set a rate for remote hands, the answer's
    `priceExGst` is that rate. Send `acceptCharge: true` to accept it for
    this request: the ticket then carries an accepted quote at that rate
    (`GET /tickets/{ticketRef}/quotes`) and we go ahead. Without it, or with
    no rate set, we quote the charge on the ticket first; the
    `ticket.quote.offered` webhook tells you, and you accept or decline it
    there. We never bill more than the amount accepted. `acceptCharge: true`
    with no rate set answers `422`.

    Another account's service answers `404`. A decommissioned service
    answers `409`.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (CreateColocationRemoteHandsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateColocationRemoteHandsResponse201 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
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
    body: CreateColocationRemoteHandsBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateColocationRemoteHandsResponse201 | Error | None:
    """ Ask for remote hands at a colocation service

     >**Required Scope(s):** colocation:create

    Asks our technicians for work at your rack, as the portal's Remote Hands
    request does. Remote hands is charged per incident, at a price you agree
    before we start.

    The request is a support ticket with the service linked. The call
    answers with the new ticket, which you follow and reply to on
    `/tickets`. It also shows on the portal's Support page.

    When your price books set a rate for remote hands, the answer's
    `priceExGst` is that rate. Send `acceptCharge: true` to accept it for
    this request: the ticket then carries an accepted quote at that rate
    (`GET /tickets/{ticketRef}/quotes`) and we go ahead. Without it, or with
    no rate set, we quote the charge on the ticket first; the
    `ticket.quote.offered` webhook tells you, and you accept or decline it
    there. We never bill more than the amount accepted. `acceptCharge: true`
    with no rate set answers `422`.

    Another account's service answers `404`. A decommissioned service
    answers `409`.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (CreateColocationRemoteHandsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateColocationRemoteHandsResponse201 | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
