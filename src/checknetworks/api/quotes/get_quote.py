from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_quote_response_200 import GetQuoteResponse200
from typing import cast



def _get_kwargs(
    quote_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/quotes/{quote_id}".format(quote_id=quote(str(quote_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetQuoteResponse200 | None:
    if response.status_code == 200:
        response_200 = GetQuoteResponse200.from_dict(response.json())



        return response_200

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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetQuoteResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    quote_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetQuoteResponse200]:
    """ Get details of an EE FBC Quote

     Returns one quote attributed to your account, in any status. It may be still being worked, held
    waiting on you (`subStatus` Pending), priced, or ended. A quote not attributed to your account
    answers 404, as a missing one does.

    We answer from what the carrier last told us. Its callbacks and an hourly re-read keep that current,
    so this call never waits on the carrier.

    Args:
        quote_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetQuoteResponse200]
     """


    kwargs = _get_kwargs(
        quote_id=quote_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    quote_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetQuoteResponse200 | None:
    """ Get details of an EE FBC Quote

     Returns one quote attributed to your account, in any status. It may be still being worked, held
    waiting on you (`subStatus` Pending), priced, or ended. A quote not attributed to your account
    answers 404, as a missing one does.

    We answer from what the carrier last told us. Its callbacks and an hourly re-read keep that current,
    so this call never waits on the carrier.

    Args:
        quote_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetQuoteResponse200
     """


    return sync_detailed(
        quote_id=quote_id,
client=client,

    ).parsed

async def asyncio_detailed(
    quote_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetQuoteResponse200]:
    """ Get details of an EE FBC Quote

     Returns one quote attributed to your account, in any status. It may be still being worked, held
    waiting on you (`subStatus` Pending), priced, or ended. A quote not attributed to your account
    answers 404, as a missing one does.

    We answer from what the carrier last told us. Its callbacks and an hourly re-read keep that current,
    so this call never waits on the carrier.

    Args:
        quote_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetQuoteResponse200]
     """


    kwargs = _get_kwargs(
        quote_id=quote_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    quote_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetQuoteResponse200 | None:
    """ Get details of an EE FBC Quote

     Returns one quote attributed to your account, in any status. It may be still being worked, held
    waiting on you (`subStatus` Pending), priced, or ended. A quote not attributed to your account
    answers 404, as a missing one does.

    We answer from what the carrier last told us. Its callbacks and an hourly re-read keep that current,
    so this call never waits on the carrier.

    Args:
        quote_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetQuoteResponse200
     """


    return (await asyncio_detailed(
        quote_id=quote_id,
client=client,

    )).parsed
