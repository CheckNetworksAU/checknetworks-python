from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_ticket_escalate_body import PostTicketEscalateBody
from ...models.post_ticket_escalate_response_200 import PostTicketEscalateResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ticket_ref: str,
    *,
    body: PostTicketEscalateBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/tickets/{ticket_ref}/escalate".format(ticket_ref=quote(str(ticket_ref), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostTicketEscalateResponse200 | None:
    if response.status_code == 200:
        response_200 = PostTicketEscalateResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostTicketEscalateResponse200]:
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
    body: PostTicketEscalateBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostTicketEscalateResponse200]:
    """ Escalate a Ticket

     >**Required Scope(s):** tickets:update

    Asks for more attention on one of your open tickets, with your reason.

    The ticket's `priority` goes up one level. `low` goes to `normal`,
    `normal` to `high` and `high` to `urgent`. An `urgent` ticket stays
    `urgent`. We work out its response targets again for the new priority.

    We email the engineer looking after the ticket, or our support team if no
    one is yet. Our staff see the ticket flagged on their list with the
    reason. We also add the escalation to the thread. The ticket read shows
    the latest as `escalation`. Escalating again replaces the reason there
    and raises the priority again. Each escalation stays on the thread.

    A resolved or closed ticket is `409`. Re-open it first.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketEscalateBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostTicketEscalateResponse200]
     """


    kwargs = _get_kwargs(
        ticket_ref=ticket_ref,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ticket_ref: str,
    *,
    client: AuthenticatedClient,
    body: PostTicketEscalateBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostTicketEscalateResponse200 | None:
    """ Escalate a Ticket

     >**Required Scope(s):** tickets:update

    Asks for more attention on one of your open tickets, with your reason.

    The ticket's `priority` goes up one level. `low` goes to `normal`,
    `normal` to `high` and `high` to `urgent`. An `urgent` ticket stays
    `urgent`. We work out its response targets again for the new priority.

    We email the engineer looking after the ticket, or our support team if no
    one is yet. Our staff see the ticket flagged on their list with the
    reason. We also add the escalation to the thread. The ticket read shows
    the latest as `escalation`. Escalating again replaces the reason there
    and raises the priority again. Each escalation stays on the thread.

    A resolved or closed ticket is `409`. Re-open it first.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketEscalateBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostTicketEscalateResponse200
     """


    return sync_detailed(
        ticket_ref=ticket_ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    ticket_ref: str,
    *,
    client: AuthenticatedClient,
    body: PostTicketEscalateBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostTicketEscalateResponse200]:
    """ Escalate a Ticket

     >**Required Scope(s):** tickets:update

    Asks for more attention on one of your open tickets, with your reason.

    The ticket's `priority` goes up one level. `low` goes to `normal`,
    `normal` to `high` and `high` to `urgent`. An `urgent` ticket stays
    `urgent`. We work out its response targets again for the new priority.

    We email the engineer looking after the ticket, or our support team if no
    one is yet. Our staff see the ticket flagged on their list with the
    reason. We also add the escalation to the thread. The ticket read shows
    the latest as `escalation`. Escalating again replaces the reason there
    and raises the priority again. Each escalation stays on the thread.

    A resolved or closed ticket is `409`. Re-open it first.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketEscalateBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostTicketEscalateResponse200]
     """


    kwargs = _get_kwargs(
        ticket_ref=ticket_ref,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ticket_ref: str,
    *,
    client: AuthenticatedClient,
    body: PostTicketEscalateBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostTicketEscalateResponse200 | None:
    """ Escalate a Ticket

     >**Required Scope(s):** tickets:update

    Asks for more attention on one of your open tickets, with your reason.

    The ticket's `priority` goes up one level. `low` goes to `normal`,
    `normal` to `high` and `high` to `urgent`. An `urgent` ticket stays
    `urgent`. We work out its response targets again for the new priority.

    We email the engineer looking after the ticket, or our support team if no
    one is yet. Our staff see the ticket flagged on their list with the
    reason. We also add the escalation to the thread. The ticket read shows
    the latest as `escalation`. Escalating again replaces the reason there
    and raises the priority again. Each escalation stays on the thread.

    A resolved or closed ticket is `409`. Re-open it first.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketEscalateBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostTicketEscalateResponse200
     """


    return (await asyncio_detailed(
        ticket_ref=ticket_ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
