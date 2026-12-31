from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_ticket_complaint_ombudsman_information_body import PostTicketComplaintOmbudsmanInformationBody
from ...models.post_ticket_complaint_ombudsman_information_response_200 import PostTicketComplaintOmbudsmanInformationResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ticket_ref: str,
    *,
    body: PostTicketComplaintOmbudsmanInformationBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/tickets/{ticket_ref}/complaint/ombudsman-information".format(ticket_ref=quote(str(ticket_ref), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostTicketComplaintOmbudsmanInformationResponse200 | None:
    if response.status_code == 200:
        response_200 = PostTicketComplaintOmbudsmanInformationResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostTicketComplaintOmbudsmanInformationResponse200]:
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
    body: PostTicketComplaintOmbudsmanInformationBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostTicketComplaintOmbudsmanInformationResponse200]:
    """ Tell a Consumer How to Go to the TIO

     A complaint still open 30 calendar days after you received it owes your
    end user the Telecommunications Industry Ombudsman's details by the next
    working day (`ombudsmanInformationDueAt`), unless they already have them.
    You can send them sooner. With `method` `email` we send them in your name
    and keep it on the ticket. With any other method you have already told
    them, and this records it. `email` when we have no address for them, or a
    closed complaint, is a `422`. A ticket that is not a complaint, or a
    complaint about us, is `409`.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketComplaintOmbudsmanInformationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostTicketComplaintOmbudsmanInformationResponse200]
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
    body: PostTicketComplaintOmbudsmanInformationBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostTicketComplaintOmbudsmanInformationResponse200 | None:
    """ Tell a Consumer How to Go to the TIO

     A complaint still open 30 calendar days after you received it owes your
    end user the Telecommunications Industry Ombudsman's details by the next
    working day (`ombudsmanInformationDueAt`), unless they already have them.
    You can send them sooner. With `method` `email` we send them in your name
    and keep it on the ticket. With any other method you have already told
    them, and this records it. `email` when we have no address for them, or a
    closed complaint, is a `422`. A ticket that is not a complaint, or a
    complaint about us, is `409`.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketComplaintOmbudsmanInformationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostTicketComplaintOmbudsmanInformationResponse200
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
    body: PostTicketComplaintOmbudsmanInformationBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostTicketComplaintOmbudsmanInformationResponse200]:
    """ Tell a Consumer How to Go to the TIO

     A complaint still open 30 calendar days after you received it owes your
    end user the Telecommunications Industry Ombudsman's details by the next
    working day (`ombudsmanInformationDueAt`), unless they already have them.
    You can send them sooner. With `method` `email` we send them in your name
    and keep it on the ticket. With any other method you have already told
    them, and this records it. `email` when we have no address for them, or a
    closed complaint, is a `422`. A ticket that is not a complaint, or a
    complaint about us, is `409`.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketComplaintOmbudsmanInformationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostTicketComplaintOmbudsmanInformationResponse200]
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
    body: PostTicketComplaintOmbudsmanInformationBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostTicketComplaintOmbudsmanInformationResponse200 | None:
    """ Tell a Consumer How to Go to the TIO

     A complaint still open 30 calendar days after you received it owes your
    end user the Telecommunications Industry Ombudsman's details by the next
    working day (`ombudsmanInformationDueAt`), unless they already have them.
    You can send them sooner. With `method` `email` we send them in your name
    and keep it on the ticket. With any other method you have already told
    them, and this records it. `email` when we have no address for them, or a
    closed complaint, is a `422`. A ticket that is not a complaint, or a
    complaint about us, is `409`.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PostTicketComplaintOmbudsmanInformationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostTicketComplaintOmbudsmanInformationResponse200
     """


    return (await asyncio_detailed(
        ticket_ref=ticket_ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
