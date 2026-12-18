from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_ticket_quotes_response_200 import GetTicketQuotesResponse200
from typing import cast



def _get_kwargs(
    ticket_ref: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tickets/{ticket_ref}/quotes".format(ticket_ref=quote(str(ticket_ref), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetTicketQuotesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetTicketQuotesResponse200.from_dict(response.json())



        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetTicketQuotesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ticket_ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetTicketQuotesResponse200]:
    """ List a Ticket's Charge Quotes

     >**Required Scope(s):** tickets:read

    Every price our staff quoted on the ticket, oldest first, with its
    state. Work that carries a charge, such as colocation remote hands or an
    extra, is quoted on its ticket before we start. Answer an `offered` one
    with the accept or decline call. The `ticket.quote.offered` webhook tells
    you when a new one is offered.

    Args:
        ticket_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTicketQuotesResponse200]
     """


    kwargs = _get_kwargs(
        ticket_ref=ticket_ref,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ticket_ref: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetTicketQuotesResponse200 | None:
    """ List a Ticket's Charge Quotes

     >**Required Scope(s):** tickets:read

    Every price our staff quoted on the ticket, oldest first, with its
    state. Work that carries a charge, such as colocation remote hands or an
    extra, is quoted on its ticket before we start. Answer an `offered` one
    with the accept or decline call. The `ticket.quote.offered` webhook tells
    you when a new one is offered.

    Args:
        ticket_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTicketQuotesResponse200
     """


    return sync_detailed(
        ticket_ref=ticket_ref,
client=client,

    ).parsed

async def asyncio_detailed(
    ticket_ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetTicketQuotesResponse200]:
    """ List a Ticket's Charge Quotes

     >**Required Scope(s):** tickets:read

    Every price our staff quoted on the ticket, oldest first, with its
    state. Work that carries a charge, such as colocation remote hands or an
    extra, is quoted on its ticket before we start. Answer an `offered` one
    with the accept or decline call. The `ticket.quote.offered` webhook tells
    you when a new one is offered.

    Args:
        ticket_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTicketQuotesResponse200]
     """


    kwargs = _get_kwargs(
        ticket_ref=ticket_ref,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ticket_ref: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetTicketQuotesResponse200 | None:
    """ List a Ticket's Charge Quotes

     >**Required Scope(s):** tickets:read

    Every price our staff quoted on the ticket, oldest first, with its
    state. Work that carries a charge, such as colocation remote hands or an
    extra, is quoted on its ticket before we start. Answer an `offered` one
    with the accept or decline call. The `ticket.quote.offered` webhook tells
    you when a new one is offered.

    Args:
        ticket_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTicketQuotesResponse200
     """


    return (await asyncio_detailed(
        ticket_ref=ticket_ref,
client=client,

    )).parsed
