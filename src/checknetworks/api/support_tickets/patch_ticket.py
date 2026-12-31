from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.patch_ticket_body import PatchTicketBody
from ...models.patch_ticket_response_200 import PatchTicketResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ticket_ref: str,
    *,
    body: PatchTicketBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/tickets/{ticket_ref}".format(ticket_ref=quote(str(ticket_ref), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PatchTicketResponse200 | None:
    if response.status_code == 200:
        response_200 = PatchTicketResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PatchTicketResponse200]:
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
    body: PatchTicketBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchTicketResponse200]:
    """ Update a Support Ticket

     Changes your ticket's status yourself. Mark it `resolved`, or set it back
    to `open` to re-open a resolved ticket. Check Networks closes tickets.
    There is no customer delete.

    Read `canResolve` and `canReopen` on the ticket first. If the ticket's
    `resolveBlockedReason` refuses a resolve, the call answers 422 with that
    reason's `code`, such as `ticket_not_open`.

    Resolving a complaint records its outcome in `complaintOutcome`. The
    default is `resolved`. An end user's complaint can be resolved this way
    once they have accepted a resolution. Otherwise record its outcome first,
    with `POST /tickets/{ticketRef}/complaint/outcome`, or the call answers 422
    with `complaint_outcome_required`. On your own complaint about us, only
    Check Networks records `closed_no_further_action`.

    When you resolve an end user's enquiry that took more than one reply, or
    was reopened, `firstContactReason` says why it was not resolved at first
    contact. When you resolve one with no reply on it, `resolvedAtFirstContact`
    says whether it was, and `firstContactReason` says why not. Both are
    optional, and ignored for other tickets. `GET /tickets/summary` counts
    them, and leaves out an enquiry with no reply and no answer. A `comment` in
    the same call is a reply. An enquiry that was reopened is never counted as
    resolved at first contact, so its answer is kept as `false`.

    `comment` is posted as a public reply before the status changes, in the
    same step.

    `partner` changes the partner the ticket is recorded for, and null clears
    it. A ticket that was merged into another refuses it with a 422.

    `priority`, `category` and `department` change your end user's own ticket.
    On a ticket you raised with us they answer 422: reply on it instead. They
    never make a complaint urgent or stop it being urgent, and never make a
    ticket a complaint. `category` takes `billing`, `technical`, `general`,
    `scam_report` or `feedback`, or the one the ticket has. Some tickets keep
    their category, such as a scam ticket with an open assistance case. A
    `technical` ticket of an end user with Priority Assistance stays `urgent`.
    Any of these answers 422 and names the field. Your end user isn't told of
    the change.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PatchTicketBody): `status`, or any of `externalRef`, `metadata`, `partner`,
            `priority`, `category` and `department` alone to change only those.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchTicketResponse200]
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
    body: PatchTicketBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchTicketResponse200 | None:
    """ Update a Support Ticket

     Changes your ticket's status yourself. Mark it `resolved`, or set it back
    to `open` to re-open a resolved ticket. Check Networks closes tickets.
    There is no customer delete.

    Read `canResolve` and `canReopen` on the ticket first. If the ticket's
    `resolveBlockedReason` refuses a resolve, the call answers 422 with that
    reason's `code`, such as `ticket_not_open`.

    Resolving a complaint records its outcome in `complaintOutcome`. The
    default is `resolved`. An end user's complaint can be resolved this way
    once they have accepted a resolution. Otherwise record its outcome first,
    with `POST /tickets/{ticketRef}/complaint/outcome`, or the call answers 422
    with `complaint_outcome_required`. On your own complaint about us, only
    Check Networks records `closed_no_further_action`.

    When you resolve an end user's enquiry that took more than one reply, or
    was reopened, `firstContactReason` says why it was not resolved at first
    contact. When you resolve one with no reply on it, `resolvedAtFirstContact`
    says whether it was, and `firstContactReason` says why not. Both are
    optional, and ignored for other tickets. `GET /tickets/summary` counts
    them, and leaves out an enquiry with no reply and no answer. A `comment` in
    the same call is a reply. An enquiry that was reopened is never counted as
    resolved at first contact, so its answer is kept as `false`.

    `comment` is posted as a public reply before the status changes, in the
    same step.

    `partner` changes the partner the ticket is recorded for, and null clears
    it. A ticket that was merged into another refuses it with a 422.

    `priority`, `category` and `department` change your end user's own ticket.
    On a ticket you raised with us they answer 422: reply on it instead. They
    never make a complaint urgent or stop it being urgent, and never make a
    ticket a complaint. `category` takes `billing`, `technical`, `general`,
    `scam_report` or `feedback`, or the one the ticket has. Some tickets keep
    their category, such as a scam ticket with an open assistance case. A
    `technical` ticket of an end user with Priority Assistance stays `urgent`.
    Any of these answers 422 and names the field. Your end user isn't told of
    the change.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PatchTicketBody): `status`, or any of `externalRef`, `metadata`, `partner`,
            `priority`, `category` and `department` alone to change only those.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchTicketResponse200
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
    body: PatchTicketBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchTicketResponse200]:
    """ Update a Support Ticket

     Changes your ticket's status yourself. Mark it `resolved`, or set it back
    to `open` to re-open a resolved ticket. Check Networks closes tickets.
    There is no customer delete.

    Read `canResolve` and `canReopen` on the ticket first. If the ticket's
    `resolveBlockedReason` refuses a resolve, the call answers 422 with that
    reason's `code`, such as `ticket_not_open`.

    Resolving a complaint records its outcome in `complaintOutcome`. The
    default is `resolved`. An end user's complaint can be resolved this way
    once they have accepted a resolution. Otherwise record its outcome first,
    with `POST /tickets/{ticketRef}/complaint/outcome`, or the call answers 422
    with `complaint_outcome_required`. On your own complaint about us, only
    Check Networks records `closed_no_further_action`.

    When you resolve an end user's enquiry that took more than one reply, or
    was reopened, `firstContactReason` says why it was not resolved at first
    contact. When you resolve one with no reply on it, `resolvedAtFirstContact`
    says whether it was, and `firstContactReason` says why not. Both are
    optional, and ignored for other tickets. `GET /tickets/summary` counts
    them, and leaves out an enquiry with no reply and no answer. A `comment` in
    the same call is a reply. An enquiry that was reopened is never counted as
    resolved at first contact, so its answer is kept as `false`.

    `comment` is posted as a public reply before the status changes, in the
    same step.

    `partner` changes the partner the ticket is recorded for, and null clears
    it. A ticket that was merged into another refuses it with a 422.

    `priority`, `category` and `department` change your end user's own ticket.
    On a ticket you raised with us they answer 422: reply on it instead. They
    never make a complaint urgent or stop it being urgent, and never make a
    ticket a complaint. `category` takes `billing`, `technical`, `general`,
    `scam_report` or `feedback`, or the one the ticket has. Some tickets keep
    their category, such as a scam ticket with an open assistance case. A
    `technical` ticket of an end user with Priority Assistance stays `urgent`.
    Any of these answers 422 and names the field. Your end user isn't told of
    the change.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PatchTicketBody): `status`, or any of `externalRef`, `metadata`, `partner`,
            `priority`, `category` and `department` alone to change only those.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchTicketResponse200]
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
    body: PatchTicketBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchTicketResponse200 | None:
    """ Update a Support Ticket

     Changes your ticket's status yourself. Mark it `resolved`, or set it back
    to `open` to re-open a resolved ticket. Check Networks closes tickets.
    There is no customer delete.

    Read `canResolve` and `canReopen` on the ticket first. If the ticket's
    `resolveBlockedReason` refuses a resolve, the call answers 422 with that
    reason's `code`, such as `ticket_not_open`.

    Resolving a complaint records its outcome in `complaintOutcome`. The
    default is `resolved`. An end user's complaint can be resolved this way
    once they have accepted a resolution. Otherwise record its outcome first,
    with `POST /tickets/{ticketRef}/complaint/outcome`, or the call answers 422
    with `complaint_outcome_required`. On your own complaint about us, only
    Check Networks records `closed_no_further_action`.

    When you resolve an end user's enquiry that took more than one reply, or
    was reopened, `firstContactReason` says why it was not resolved at first
    contact. When you resolve one with no reply on it, `resolvedAtFirstContact`
    says whether it was, and `firstContactReason` says why not. Both are
    optional, and ignored for other tickets. `GET /tickets/summary` counts
    them, and leaves out an enquiry with no reply and no answer. A `comment` in
    the same call is a reply. An enquiry that was reopened is never counted as
    resolved at first contact, so its answer is kept as `false`.

    `comment` is posted as a public reply before the status changes, in the
    same step.

    `partner` changes the partner the ticket is recorded for, and null clears
    it. A ticket that was merged into another refuses it with a 422.

    `priority`, `category` and `department` change your end user's own ticket.
    On a ticket you raised with us they answer 422: reply on it instead. They
    never make a complaint urgent or stop it being urgent, and never make a
    ticket a complaint. `category` takes `billing`, `technical`, `general`,
    `scam_report` or `feedback`, or the one the ticket has. Some tickets keep
    their category, such as a scam ticket with an open assistance case. A
    `technical` ticket of an end user with Priority Assistance stays `urgent`.
    Any of these answers 422 and names the field. Your end user isn't told of
    the change.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PatchTicketBody): `status`, or any of `externalRef`, `metadata`, `partner`,
            `priority`, `category` and `department` alone to change only those.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchTicketResponse200
     """


    return (await asyncio_detailed(
        ticket_ref=ticket_ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
