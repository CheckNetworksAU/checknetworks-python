from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_service_usage_response_200 import GetDataServiceUsageResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    period: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["period"] = period


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/services/{ref}/usage".format(ref=quote(str(ref), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataServiceUsageResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataServiceUsageResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataServiceUsageResponse200]:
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
    period: str | Unset = UNSET,

) -> Response[Error | GetDataServiceUsageResponse200]:
    """ Retrieve a Service's Usage

     Returns one month of a service's data usage, in total and by day. These
    are the figures your portal's usage card shows. We report usage and
    never charge for it.

    `period` is a month, `YYYY-MM`, in the last 13 months. It defaults to
    the current month, counted up to now (`complete` is false).

    Months and days follow your bill's calendar, not UTC. That is your
    account's time zone, the zone your invoices are cut in. You set it in
    the Wholesale Portal's Company Settings, and it is Brisbane until you
    set another. A sample at 2 am on the 1st there counts in the new month
    and on that day. Send `CN-Time-Zone` to have the months and days on your
    own zone instead. `from` and `to` carry the zone's offset.

    Args:
        ref (str):
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceUsageResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
period=period,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ref: str,
    *,
    client: AuthenticatedClient,
    period: str | Unset = UNSET,

) -> Error | GetDataServiceUsageResponse200 | None:
    """ Retrieve a Service's Usage

     Returns one month of a service's data usage, in total and by day. These
    are the figures your portal's usage card shows. We report usage and
    never charge for it.

    `period` is a month, `YYYY-MM`, in the last 13 months. It defaults to
    the current month, counted up to now (`complete` is false).

    Months and days follow your bill's calendar, not UTC. That is your
    account's time zone, the zone your invoices are cut in. You set it in
    the Wholesale Portal's Company Settings, and it is Brisbane until you
    set another. A sample at 2 am on the 1st there counts in the new month
    and on that day. Send `CN-Time-Zone` to have the months and days on your
    own zone instead. `from` and `to` carry the zone's offset.

    Args:
        ref (str):
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceUsageResponse200
     """


    return sync_detailed(
        ref=ref,
client=client,
period=period,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    period: str | Unset = UNSET,

) -> Response[Error | GetDataServiceUsageResponse200]:
    """ Retrieve a Service's Usage

     Returns one month of a service's data usage, in total and by day. These
    are the figures your portal's usage card shows. We report usage and
    never charge for it.

    `period` is a month, `YYYY-MM`, in the last 13 months. It defaults to
    the current month, counted up to now (`complete` is false).

    Months and days follow your bill's calendar, not UTC. That is your
    account's time zone, the zone your invoices are cut in. You set it in
    the Wholesale Portal's Company Settings, and it is Brisbane until you
    set another. A sample at 2 am on the 1st there counts in the new month
    and on that day. Send `CN-Time-Zone` to have the months and days on your
    own zone instead. `from` and `to` carry the zone's offset.

    Args:
        ref (str):
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceUsageResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
period=period,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ref: str,
    *,
    client: AuthenticatedClient,
    period: str | Unset = UNSET,

) -> Error | GetDataServiceUsageResponse200 | None:
    """ Retrieve a Service's Usage

     Returns one month of a service's data usage, in total and by day. These
    are the figures your portal's usage card shows. We report usage and
    never charge for it.

    `period` is a month, `YYYY-MM`, in the last 13 months. It defaults to
    the current month, counted up to now (`complete` is false).

    Months and days follow your bill's calendar, not UTC. That is your
    account's time zone, the zone your invoices are cut in. You set it in
    the Wholesale Portal's Company Settings, and it is Brisbane until you
    set another. A sample at 2 am on the 1st there counts in the new month
    and on that day. Send `CN-Time-Zone` to have the months and days on your
    own zone instead. `from` and `to` carry the zone's offset.

    Args:
        ref (str):
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceUsageResponse200
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
period=period,

    )).parsed
