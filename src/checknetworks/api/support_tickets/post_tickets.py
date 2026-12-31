from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_tickets_files_body import PostTicketsFilesBody
from ...models.post_tickets_response_201 import PostTicketsResponse201
from ...models.ticket_create_request import TicketCreateRequest
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body:    TicketCreateRequest  |     PostTicketsFilesBody  | Unset = UNSET,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/tickets",
        "params": params,
    }

    if isinstance(body, TicketCreateRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, PostTicketsFilesBody):
        _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostTicketsResponse201 | None:
    if response.status_code == 201:
        response_201 = PostTicketsResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostTicketsResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body:    TicketCreateRequest  |     PostTicketsFilesBody  | Unset = UNSET,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostTicketsResponse201]:
    """ Raise a Support Ticket

     Opens a new support ticket on your account with its first message.
    The response includes the ticket's `reference` (`INC-XXXXXX`), which
    addresses the ticket in all other endpoints.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (TicketCreateRequest):
        body (PostTicketsFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostTicketsResponse201]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body:    TicketCreateRequest  |     PostTicketsFilesBody  | Unset = UNSET,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostTicketsResponse201 | None:
    """ Raise a Support Ticket

     Opens a new support ticket on your account with its first message.
    The response includes the ticket's `reference` (`INC-XXXXXX`), which
    addresses the ticket in all other endpoints.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (TicketCreateRequest):
        body (PostTicketsFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostTicketsResponse201
     """


    return sync_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body:    TicketCreateRequest  |     PostTicketsFilesBody  | Unset = UNSET,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostTicketsResponse201]:
    """ Raise a Support Ticket

     Opens a new support ticket on your account with its first message.
    The response includes the ticket's `reference` (`INC-XXXXXX`), which
    addresses the ticket in all other endpoints.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (TicketCreateRequest):
        body (PostTicketsFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostTicketsResponse201]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body:    TicketCreateRequest  |     PostTicketsFilesBody  | Unset = UNSET,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostTicketsResponse201 | None:
    """ Raise a Support Ticket

     Opens a new support ticket on your account with its first message.
    The response includes the ticket's `reference` (`INC-XXXXXX`), which
    addresses the ticket in all other endpoints.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (TicketCreateRequest):
        body (PostTicketsFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostTicketsResponse201
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
