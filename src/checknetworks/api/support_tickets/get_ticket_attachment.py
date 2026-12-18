from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...types import File, FileTypes
from io import BytesIO
from typing import cast
from uuid import UUID



def _get_kwargs(
    ticket_ref: str,
    attachment_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tickets/{ticket_ref}/attachments/{attachment_id}".format(ticket_ref=quote(str(ticket_ref), safe=""),attachment_id=quote(str(attachment_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | File | None:
    if response.status_code == 200:
        response_200 = File(
             payload = BytesIO(response.content)
        )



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | File]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ticket_ref: str,
    attachment_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | File]:
    """ Download a Ticket Attachment

     Streams the attachment's content. The response's `Content-Type` is the
    file's stored MIME type. Images are served inline. Other files are served
    as a download, with a `Content-Disposition` header. Only attachments on
    the ticket's public messages are available.

    Args:
        ticket_ref (str):
        attachment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | File]
     """


    kwargs = _get_kwargs(
        ticket_ref=ticket_ref,
attachment_id=attachment_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ticket_ref: str,
    attachment_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | File | None:
    """ Download a Ticket Attachment

     Streams the attachment's content. The response's `Content-Type` is the
    file's stored MIME type. Images are served inline. Other files are served
    as a download, with a `Content-Disposition` header. Only attachments on
    the ticket's public messages are available.

    Args:
        ticket_ref (str):
        attachment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | File
     """


    return sync_detailed(
        ticket_ref=ticket_ref,
attachment_id=attachment_id,
client=client,

    ).parsed

async def asyncio_detailed(
    ticket_ref: str,
    attachment_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | File]:
    """ Download a Ticket Attachment

     Streams the attachment's content. The response's `Content-Type` is the
    file's stored MIME type. Images are served inline. Other files are served
    as a download, with a `Content-Disposition` header. Only attachments on
    the ticket's public messages are available.

    Args:
        ticket_ref (str):
        attachment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | File]
     """


    kwargs = _get_kwargs(
        ticket_ref=ticket_ref,
attachment_id=attachment_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ticket_ref: str,
    attachment_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | File | None:
    """ Download a Ticket Attachment

     Streams the attachment's content. The response's `Content-Type` is the
    file's stored MIME type. Images are served inline. Other files are served
    as a download, with a `Content-Disposition` header. Only attachments on
    the ticket's public messages are available.

    Args:
        ticket_ref (str):
        attachment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | File
     """


    return (await asyncio_detailed(
        ticket_ref=ticket_ref,
attachment_id=attachment_id,
client=client,

    )).parsed
