from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_service_disconnect_quote_response_200 import GetDataServiceDisconnectQuoteResponse200
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    ref: str,
    *,
    cease_on: datetime.date | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_cease_on: str | Unset = UNSET
    if not isinstance(cease_on, Unset):
        json_cease_on = cease_on.isoformat()
    params["ceaseOn"] = json_cease_on


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/services/{ref}/disconnect-quote".format(ref=quote(str(ref), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataServiceDisconnectQuoteResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataServiceDisconnectQuoteResponse200.from_dict(response.json())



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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataServiceDisconnectQuoteResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    cease_on: datetime.date | Unset = UNSET,

) -> Response[Error | GetDataServiceDisconnectQuoteResponse200]:
    """ Price a Disconnect

     Prices what disconnecting the service would charge if it ceased on
    `ceaseOn`. It uses the same early termination quotes the cease bills, so
    you can tell your customer before you place the disconnect. There is one
    line per open subscription, which is the plan and each add-on. A line
    past its term charges nothing.

    `ceaseOn` is a Sydney calendar day from today to 90 days ahead. That is
    the window a disconnect accepts. It defaults to today. Reading the quote
    books nothing and changes nothing.

    Args:
        ref (str):
        cease_on (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceDisconnectQuoteResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
cease_on=cease_on,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ref: str,
    *,
    client: AuthenticatedClient,
    cease_on: datetime.date | Unset = UNSET,

) -> Error | GetDataServiceDisconnectQuoteResponse200 | None:
    """ Price a Disconnect

     Prices what disconnecting the service would charge if it ceased on
    `ceaseOn`. It uses the same early termination quotes the cease bills, so
    you can tell your customer before you place the disconnect. There is one
    line per open subscription, which is the plan and each add-on. A line
    past its term charges nothing.

    `ceaseOn` is a Sydney calendar day from today to 90 days ahead. That is
    the window a disconnect accepts. It defaults to today. Reading the quote
    books nothing and changes nothing.

    Args:
        ref (str):
        cease_on (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceDisconnectQuoteResponse200
     """


    return sync_detailed(
        ref=ref,
client=client,
cease_on=cease_on,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    cease_on: datetime.date | Unset = UNSET,

) -> Response[Error | GetDataServiceDisconnectQuoteResponse200]:
    """ Price a Disconnect

     Prices what disconnecting the service would charge if it ceased on
    `ceaseOn`. It uses the same early termination quotes the cease bills, so
    you can tell your customer before you place the disconnect. There is one
    line per open subscription, which is the plan and each add-on. A line
    past its term charges nothing.

    `ceaseOn` is a Sydney calendar day from today to 90 days ahead. That is
    the window a disconnect accepts. It defaults to today. Reading the quote
    books nothing and changes nothing.

    Args:
        ref (str):
        cease_on (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceDisconnectQuoteResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
cease_on=cease_on,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ref: str,
    *,
    client: AuthenticatedClient,
    cease_on: datetime.date | Unset = UNSET,

) -> Error | GetDataServiceDisconnectQuoteResponse200 | None:
    """ Price a Disconnect

     Prices what disconnecting the service would charge if it ceased on
    `ceaseOn`. It uses the same early termination quotes the cease bills, so
    you can tell your customer before you place the disconnect. There is one
    line per open subscription, which is the plan and each add-on. A line
    past its term charges nothing.

    `ceaseOn` is a Sydney calendar day from today to 90 days ahead. That is
    the window a disconnect accepts. It defaults to today. Reading the quote
    books nothing and changes nothing.

    Args:
        ref (str):
        cease_on (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceDisconnectQuoteResponse200
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
cease_on=cease_on,

    )).parsed
