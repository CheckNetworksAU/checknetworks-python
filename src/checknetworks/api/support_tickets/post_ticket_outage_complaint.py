from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_ticket_outage_complaint_body import PostTicketOutageComplaintBody
from ...models.post_ticket_outage_complaint_response_200 import PostTicketOutageComplaintResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ticket_ref: str,
    *,
    body: PostTicketOutageComplaintBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/tickets/{ticket_ref}/outage-complaint".format(ticket_ref=quote(str(ticket_ref), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostTicketOutageComplaintResponse200 | None:
    if response.status_code == 200:
        response_200 = PostTicketOutageComplaintResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostTicketOutageComplaintResponse200]:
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
    body: PostTicketOutageComplaintBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostTicketOutageComplaintResponse200]:
    """ Decide Whether a Report Is a Network Outage Complaint

     Use this as soon as an end user tells you their service isn't working. It
    is a network outage complaint if you have reason to suspect a network
    outage and it affects them. We then email them the acknowledgement, and the
    steps below apply in place of the ordinary complaint's deadlines. A ticket
    already marked a complaint moves to this track, and what you recorded stays
    on it.

    `ordinary_complaint` marks the ticket a complaint. `natural_disaster_exempt`
    is for an outage caused only by a natural disaster, and starts nothing.
    A service with Priority Assistance is always urgent.

    You can decide once. A second call, a ticket that is not open, or a ticket
    that is not your end user's own is `409`.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketOutageComplaintBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostTicketOutageComplaintResponse200]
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
    body: PostTicketOutageComplaintBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostTicketOutageComplaintResponse200 | None:
    """ Decide Whether a Report Is a Network Outage Complaint

     Use this as soon as an end user tells you their service isn't working. It
    is a network outage complaint if you have reason to suspect a network
    outage and it affects them. We then email them the acknowledgement, and the
    steps below apply in place of the ordinary complaint's deadlines. A ticket
    already marked a complaint moves to this track, and what you recorded stays
    on it.

    `ordinary_complaint` marks the ticket a complaint. `natural_disaster_exempt`
    is for an outage caused only by a natural disaster, and starts nothing.
    A service with Priority Assistance is always urgent.

    You can decide once. A second call, a ticket that is not open, or a ticket
    that is not your end user's own is `409`.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketOutageComplaintBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostTicketOutageComplaintResponse200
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
    body: PostTicketOutageComplaintBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostTicketOutageComplaintResponse200]:
    """ Decide Whether a Report Is a Network Outage Complaint

     Use this as soon as an end user tells you their service isn't working. It
    is a network outage complaint if you have reason to suspect a network
    outage and it affects them. We then email them the acknowledgement, and the
    steps below apply in place of the ordinary complaint's deadlines. A ticket
    already marked a complaint moves to this track, and what you recorded stays
    on it.

    `ordinary_complaint` marks the ticket a complaint. `natural_disaster_exempt`
    is for an outage caused only by a natural disaster, and starts nothing.
    A service with Priority Assistance is always urgent.

    You can decide once. A second call, a ticket that is not open, or a ticket
    that is not your end user's own is `409`.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketOutageComplaintBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostTicketOutageComplaintResponse200]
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
    body: PostTicketOutageComplaintBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostTicketOutageComplaintResponse200 | None:
    """ Decide Whether a Report Is a Network Outage Complaint

     Use this as soon as an end user tells you their service isn't working. It
    is a network outage complaint if you have reason to suspect a network
    outage and it affects them. We then email them the acknowledgement, and the
    steps below apply in place of the ordinary complaint's deadlines. A ticket
    already marked a complaint moves to this track, and what you recorded stays
    on it.

    `ordinary_complaint` marks the ticket a complaint. `natural_disaster_exempt`
    is for an outage caused only by a natural disaster, and starts nothing.
    A service with Priority Assistance is always urgent.

    You can decide once. A second call, a ticket that is not open, or a ticket
    that is not your end user's own is `409`.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketOutageComplaintBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostTicketOutageComplaintResponse200
     """


    return (await asyncio_detailed(
        ticket_ref=ticket_ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
