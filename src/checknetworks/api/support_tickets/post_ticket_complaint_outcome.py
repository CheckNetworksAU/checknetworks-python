from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_ticket_complaint_outcome_body import PostTicketComplaintOutcomeBody
from ...models.post_ticket_complaint_outcome_response_200 import PostTicketComplaintOutcomeResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ticket_ref: str,
    *,
    body: PostTicketComplaintOutcomeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/tickets/{ticket_ref}/complaint/outcome".format(ticket_ref=quote(str(ticket_ref), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostTicketComplaintOutcomeResponse200 | None:
    if response.status_code == 200:
        response_200 = PostTicketComplaintOutcomeResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostTicketComplaintOutcomeResponse200]:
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
    body: PostTicketComplaintOutcomeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostTicketComplaintOutcomeResponse200]:
    """ Record a Complaint's Outcome

     Records how your end user's complaint ended. The ticket itself stays open:
    resolve it with `PATCH /tickets/{ticketRef}`. A complaint can only close
    one of these ways, and anything else is a `422`:

    - Your end user agreed. Send `consentMethod` and `consentAt`. A resolution
      they accepted counts, so `resolved` then needs neither.
    - Nothing more can be done, or it is frivolous or vexatious. Send
      `outcome` `closed_no_further_action` with `reason`. We email them the
      reason and how to go to the TIO.
    - You could not reach them. Send `outcome` `unresolved` with
      `unableToContact` `true`, after the attempts and the invitation, once
      its last day has passed with no reply.

    A complaint that already has an outcome is `409`, and so is a ticket that
    is not a complaint, or a complaint about us.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketComplaintOutcomeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostTicketComplaintOutcomeResponse200]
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
    body: PostTicketComplaintOutcomeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostTicketComplaintOutcomeResponse200 | None:
    """ Record a Complaint's Outcome

     Records how your end user's complaint ended. The ticket itself stays open:
    resolve it with `PATCH /tickets/{ticketRef}`. A complaint can only close
    one of these ways, and anything else is a `422`:

    - Your end user agreed. Send `consentMethod` and `consentAt`. A resolution
      they accepted counts, so `resolved` then needs neither.
    - Nothing more can be done, or it is frivolous or vexatious. Send
      `outcome` `closed_no_further_action` with `reason`. We email them the
      reason and how to go to the TIO.
    - You could not reach them. Send `outcome` `unresolved` with
      `unableToContact` `true`, after the attempts and the invitation, once
      its last day has passed with no reply.

    A complaint that already has an outcome is `409`, and so is a ticket that
    is not a complaint, or a complaint about us.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketComplaintOutcomeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostTicketComplaintOutcomeResponse200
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
    body: PostTicketComplaintOutcomeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostTicketComplaintOutcomeResponse200]:
    """ Record a Complaint's Outcome

     Records how your end user's complaint ended. The ticket itself stays open:
    resolve it with `PATCH /tickets/{ticketRef}`. A complaint can only close
    one of these ways, and anything else is a `422`:

    - Your end user agreed. Send `consentMethod` and `consentAt`. A resolution
      they accepted counts, so `resolved` then needs neither.
    - Nothing more can be done, or it is frivolous or vexatious. Send
      `outcome` `closed_no_further_action` with `reason`. We email them the
      reason and how to go to the TIO.
    - You could not reach them. Send `outcome` `unresolved` with
      `unableToContact` `true`, after the attempts and the invitation, once
      its last day has passed with no reply.

    A complaint that already has an outcome is `409`, and so is a ticket that
    is not a complaint, or a complaint about us.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketComplaintOutcomeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostTicketComplaintOutcomeResponse200]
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
    body: PostTicketComplaintOutcomeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostTicketComplaintOutcomeResponse200 | None:
    """ Record a Complaint's Outcome

     Records how your end user's complaint ended. The ticket itself stays open:
    resolve it with `PATCH /tickets/{ticketRef}`. A complaint can only close
    one of these ways, and anything else is a `422`:

    - Your end user agreed. Send `consentMethod` and `consentAt`. A resolution
      they accepted counts, so `resolved` then needs neither.
    - Nothing more can be done, or it is frivolous or vexatious. Send
      `outcome` `closed_no_further_action` with `reason`. We email them the
      reason and how to go to the TIO.
    - You could not reach them. Send `outcome` `unresolved` with
      `unableToContact` `true`, after the attempts and the invitation, once
      its last day has passed with no reply.

    A complaint that already has an outcome is `409`, and so is a ticket that
    is not a complaint, or a complaint about us.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketComplaintOutcomeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostTicketComplaintOutcomeResponse200
     """


    return (await asyncio_detailed(
        ticket_ref=ticket_ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
