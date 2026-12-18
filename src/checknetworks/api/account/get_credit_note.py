from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_credit_note_response_200 import GetCreditNoteResponse200
from typing import cast



def _get_kwargs(
    credit_note_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/credit-notes/{credit_note_id}".format(credit_note_id=quote(str(credit_note_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetCreditNoteResponse200 | None:
    if response.status_code == 200:
        response_200 = GetCreditNoteResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetCreditNoteResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    credit_note_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetCreditNoteResponse200]:
    """ Get Credit Note

     >**Required Scope(s):** billing:read

    Returns the full details of one credit note, including its lines.
    A credit note that is not yet issued, or is outside your account, returns
    `404`.

    Args:
        credit_note_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetCreditNoteResponse200]
     """


    kwargs = _get_kwargs(
        credit_note_id=credit_note_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    credit_note_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetCreditNoteResponse200 | None:
    """ Get Credit Note

     >**Required Scope(s):** billing:read

    Returns the full details of one credit note, including its lines.
    A credit note that is not yet issued, or is outside your account, returns
    `404`.

    Args:
        credit_note_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetCreditNoteResponse200
     """


    return sync_detailed(
        credit_note_id=credit_note_id,
client=client,

    ).parsed

async def asyncio_detailed(
    credit_note_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetCreditNoteResponse200]:
    """ Get Credit Note

     >**Required Scope(s):** billing:read

    Returns the full details of one credit note, including its lines.
    A credit note that is not yet issued, or is outside your account, returns
    `404`.

    Args:
        credit_note_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetCreditNoteResponse200]
     """


    kwargs = _get_kwargs(
        credit_note_id=credit_note_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    credit_note_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetCreditNoteResponse200 | None:
    """ Get Credit Note

     >**Required Scope(s):** billing:read

    Returns the full details of one credit note, including its lines.
    A credit note that is not yet issued, or is outside your account, returns
    `404`.

    Args:
        credit_note_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetCreditNoteResponse200
     """


    return (await asyncio_detailed(
        credit_note_id=credit_note_id,
client=client,

    )).parsed
