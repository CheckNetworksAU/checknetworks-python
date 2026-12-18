from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_ticket_message_files_body import PostTicketMessageFilesBody
from ...models.post_ticket_message_json_body import PostTicketMessageJsonBody
from ...models.post_ticket_message_response_201 import PostTicketMessageResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ticket_ref: str,
    *,
    body:    PostTicketMessageJsonBody  |     PostTicketMessageFilesBody  | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/tickets/{ticket_ref}/messages".format(ticket_ref=quote(str(ticket_ref), safe=""),),
    }

    if isinstance(body, PostTicketMessageJsonBody):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, PostTicketMessageFilesBody):
        _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostTicketMessageResponse201 | None:
    if response.status_code == 201:
        response_201 = PostTicketMessageResponse201.from_dict(response.json())



        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostTicketMessageResponse201]:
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
    body:    PostTicketMessageJsonBody  |     PostTicketMessageFilesBody  | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostTicketMessageResponse201]:
    """ Reply to a Support Ticket

     Appends a reply to the ticket's conversation thread. Replying to a
    resolved ticket re-opens it. Replying to a closed ticket opens a new
    ticket instead, with the same end user, category and related record, the
    subject `Follow-up to {ticketRef}: {subject}` and your reply as its first
    message, linked to the closed one. The answer is still `201`: `result` is
    that first message and `newTicket` is the new ticket's reference. The
    closed ticket stays closed. To attach files, send
    `multipart/form-data` with an `attachments[]` field. `body` is required
    unless you send `attachments[]`. A reply can be just a file, such as a
    screenshot or a log.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketMessageJsonBody):
        body (PostTicketMessageFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostTicketMessageResponse201]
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
    body:    PostTicketMessageJsonBody  |     PostTicketMessageFilesBody  | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostTicketMessageResponse201 | None:
    """ Reply to a Support Ticket

     Appends a reply to the ticket's conversation thread. Replying to a
    resolved ticket re-opens it. Replying to a closed ticket opens a new
    ticket instead, with the same end user, category and related record, the
    subject `Follow-up to {ticketRef}: {subject}` and your reply as its first
    message, linked to the closed one. The answer is still `201`: `result` is
    that first message and `newTicket` is the new ticket's reference. The
    closed ticket stays closed. To attach files, send
    `multipart/form-data` with an `attachments[]` field. `body` is required
    unless you send `attachments[]`. A reply can be just a file, such as a
    screenshot or a log.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketMessageJsonBody):
        body (PostTicketMessageFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostTicketMessageResponse201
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
    body:    PostTicketMessageJsonBody  |     PostTicketMessageFilesBody  | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostTicketMessageResponse201]:
    """ Reply to a Support Ticket

     Appends a reply to the ticket's conversation thread. Replying to a
    resolved ticket re-opens it. Replying to a closed ticket opens a new
    ticket instead, with the same end user, category and related record, the
    subject `Follow-up to {ticketRef}: {subject}` and your reply as its first
    message, linked to the closed one. The answer is still `201`: `result` is
    that first message and `newTicket` is the new ticket's reference. The
    closed ticket stays closed. To attach files, send
    `multipart/form-data` with an `attachments[]` field. `body` is required
    unless you send `attachments[]`. A reply can be just a file, such as a
    screenshot or a log.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketMessageJsonBody):
        body (PostTicketMessageFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostTicketMessageResponse201]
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
    body:    PostTicketMessageJsonBody  |     PostTicketMessageFilesBody  | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostTicketMessageResponse201 | None:
    """ Reply to a Support Ticket

     Appends a reply to the ticket's conversation thread. Replying to a
    resolved ticket re-opens it. Replying to a closed ticket opens a new
    ticket instead, with the same end user, category and related record, the
    subject `Follow-up to {ticketRef}: {subject}` and your reply as its first
    message, linked to the closed one. The answer is still `201`: `result` is
    that first message and `newTicket` is the new ticket's reference. The
    closed ticket stays closed. To attach files, send
    `multipart/form-data` with an `attachments[]` field. `body` is required
    unless you send `attachments[]`. A reply can be just a file, such as a
    screenshot or a log.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketMessageJsonBody):
        body (PostTicketMessageFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostTicketMessageResponse201
     """


    return (await asyncio_detailed(
        ticket_ref=ticket_ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
