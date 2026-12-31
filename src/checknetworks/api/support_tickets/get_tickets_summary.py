from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_tickets_summary_response_200 import GetTicketsSummaryResponse200
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tickets/summary",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetTicketsSummaryResponse200 | None:
    if response.status_code == 200:
        response_200 = GetTicketsSummaryResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetTicketsSummaryResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | GetTicketsSummaryResponse200]:
    """ Summarise Support Tickets

     Returns the figures the portal's Support Reports page shows, over the
    tickets raised in a date range. They are counts by status, priority and
    category, volume by month, how often the first response and the
    resolution met their targets, the average response and resolution times,
    and satisfaction. Without `from` and `to`, the range is the last 90 days
    to today. The days are calendar days in your account's time zone, and so
    are the months in `volumeByMonth`. That time zone is Australia/Brisbane
    unless you set another. An end user's safety complaint is counted like
    any other. A safety complaint about your own account is in none of the
    figures, as it is in no ticket list. `GET /tickets/export` gives the rows
    behind them.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTicketsSummaryResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | GetTicketsSummaryResponse200 | None:
    """ Summarise Support Tickets

     Returns the figures the portal's Support Reports page shows, over the
    tickets raised in a date range. They are counts by status, priority and
    category, volume by month, how often the first response and the
    resolution met their targets, the average response and resolution times,
    and satisfaction. Without `from` and `to`, the range is the last 90 days
    to today. The days are calendar days in your account's time zone, and so
    are the months in `volumeByMonth`. That time zone is Australia/Brisbane
    unless you set another. An end user's safety complaint is counted like
    any other. A safety complaint about your own account is in none of the
    figures, as it is in no ticket list. `GET /tickets/export` gives the rows
    behind them.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTicketsSummaryResponse200
     """


    return sync_detailed(
        client=client,
from_=from_,
to=to,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | GetTicketsSummaryResponse200]:
    """ Summarise Support Tickets

     Returns the figures the portal's Support Reports page shows, over the
    tickets raised in a date range. They are counts by status, priority and
    category, volume by month, how often the first response and the
    resolution met their targets, the average response and resolution times,
    and satisfaction. Without `from` and `to`, the range is the last 90 days
    to today. The days are calendar days in your account's time zone, and so
    are the months in `volumeByMonth`. That time zone is Australia/Brisbane
    unless you set another. An end user's safety complaint is counted like
    any other. A safety complaint about your own account is in none of the
    figures, as it is in no ticket list. `GET /tickets/export` gives the rows
    behind them.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTicketsSummaryResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | GetTicketsSummaryResponse200 | None:
    """ Summarise Support Tickets

     Returns the figures the portal's Support Reports page shows, over the
    tickets raised in a date range. They are counts by status, priority and
    category, volume by month, how often the first response and the
    resolution met their targets, the average response and resolution times,
    and satisfaction. Without `from` and `to`, the range is the last 90 days
    to today. The days are calendar days in your account's time zone, and so
    are the months in `volumeByMonth`. That time zone is Australia/Brisbane
    unless you set another. An end user's safety complaint is counted like
    any other. A safety complaint about your own account is in none of the
    figures, as it is in no ticket list. `GET /tickets/export` gives the rows
    behind them.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTicketsSummaryResponse200
     """


    return (await asyncio_detailed(
        client=client,
from_=from_,
to=to,
brand=brand,

    )).parsed
