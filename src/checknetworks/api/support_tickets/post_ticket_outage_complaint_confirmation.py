from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_ticket_outage_complaint_confirmation_body import PostTicketOutageComplaintConfirmationBody
from ...models.post_ticket_outage_complaint_confirmation_response_200 import PostTicketOutageComplaintConfirmationResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ticket_ref: str,
    *,
    body: PostTicketOutageComplaintConfirmationBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/tickets/{ticket_ref}/outage-complaint/confirmation".format(ticket_ref=quote(str(ticket_ref), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostTicketOutageComplaintConfirmationResponse200 | None:
    if response.status_code == 200:
        response_200 = PostTicketOutageComplaintConfirmationResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostTicketOutageComplaintConfirmationResponse200]:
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
    body: PostTicketOutageComplaintConfirmationBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostTicketOutageComplaintConfirmationResponse200]:
    """ Record Whether Their Service Works

     What your end user said after the written notice. `true` lets the complaint
    close straight away. `false` on an urgent complaint sets
    `furtherStepsDueAt`, 2 working days from now. Send it again when their
    answer changes. Before the written notice, and on a ticket that is not your
    end user's open network outage complaint, it is `409`.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketOutageComplaintConfirmationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostTicketOutageComplaintConfirmationResponse200]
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
    body: PostTicketOutageComplaintConfirmationBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostTicketOutageComplaintConfirmationResponse200 | None:
    """ Record Whether Their Service Works

     What your end user said after the written notice. `true` lets the complaint
    close straight away. `false` on an urgent complaint sets
    `furtherStepsDueAt`, 2 working days from now. Send it again when their
    answer changes. Before the written notice, and on a ticket that is not your
    end user's open network outage complaint, it is `409`.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketOutageComplaintConfirmationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostTicketOutageComplaintConfirmationResponse200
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
    body: PostTicketOutageComplaintConfirmationBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostTicketOutageComplaintConfirmationResponse200]:
    """ Record Whether Their Service Works

     What your end user said after the written notice. `true` lets the complaint
    close straight away. `false` on an urgent complaint sets
    `furtherStepsDueAt`, 2 working days from now. Send it again when their
    answer changes. Before the written notice, and on a ticket that is not your
    end user's open network outage complaint, it is `409`.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketOutageComplaintConfirmationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostTicketOutageComplaintConfirmationResponse200]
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
    body: PostTicketOutageComplaintConfirmationBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostTicketOutageComplaintConfirmationResponse200 | None:
    """ Record Whether Their Service Works

     What your end user said after the written notice. `true` lets the complaint
    close straight away. `false` on an urgent complaint sets
    `furtherStepsDueAt`, 2 working days from now. Send it again when their
    answer changes. Before the written notice, and on a ticket that is not your
    end user's open network outage complaint, it is `409`.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketOutageComplaintConfirmationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostTicketOutageComplaintConfirmationResponse200
     """


    return (await asyncio_detailed(
        ticket_ref=ticket_ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
