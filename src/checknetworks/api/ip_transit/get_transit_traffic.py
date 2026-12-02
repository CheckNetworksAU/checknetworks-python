from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_transit_traffic_response_200 import GetTransitTrafficResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    service_number: str,
    *,
    period: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["period"] = period


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/transit/services/{service_number}/traffic".format(service_number=quote(str(service_number), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetTransitTrafficResponse200 | None:
    if response.status_code == 200:
        response_200 = GetTransitTrafficResponse200.from_dict(response.json())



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

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetTransitTrafficResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    service_number: str,
    *,
    client: AuthenticatedClient,
    period: str | Unset = UNSET,

) -> Response[Error | GetTransitTrafficResponse200]:
    """ Get IP Transit Traffic

     >**Required Scope(s):** transit:read

    One month's traffic on the service: hourly averages in and out, and the
    95th percentile. A burstable service is billed on the 95th percentile:
    the higher of in and out, over 5-minute samples across the days it was
    live in the month, held to its burst limit. Each Mbps above the commit
    is billed at the offering's burst rate. This is measured the way the
    month is billed. For the current month it is the figure so far.

    `period` is a month, `YYYY-MM`, one of the last 13. It defaults to this
    month. Months follow the bill's calendar, Brisbane time. Any other value
    is `422`.

    A service we have not set up yet answers `409`. If traffic cannot be
    read just then, the answer is `503`. Try again shortly.

    Args:
        service_number (str):
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTransitTrafficResponse200]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
period=period,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    service_number: str,
    *,
    client: AuthenticatedClient,
    period: str | Unset = UNSET,

) -> Error | GetTransitTrafficResponse200 | None:
    """ Get IP Transit Traffic

     >**Required Scope(s):** transit:read

    One month's traffic on the service: hourly averages in and out, and the
    95th percentile. A burstable service is billed on the 95th percentile:
    the higher of in and out, over 5-minute samples across the days it was
    live in the month, held to its burst limit. Each Mbps above the commit
    is billed at the offering's burst rate. This is measured the way the
    month is billed. For the current month it is the figure so far.

    `period` is a month, `YYYY-MM`, one of the last 13. It defaults to this
    month. Months follow the bill's calendar, Brisbane time. Any other value
    is `422`.

    A service we have not set up yet answers `409`. If traffic cannot be
    read just then, the answer is `503`. Try again shortly.

    Args:
        service_number (str):
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTransitTrafficResponse200
     """


    return sync_detailed(
        service_number=service_number,
client=client,
period=period,

    ).parsed

async def asyncio_detailed(
    service_number: str,
    *,
    client: AuthenticatedClient,
    period: str | Unset = UNSET,

) -> Response[Error | GetTransitTrafficResponse200]:
    """ Get IP Transit Traffic

     >**Required Scope(s):** transit:read

    One month's traffic on the service: hourly averages in and out, and the
    95th percentile. A burstable service is billed on the 95th percentile:
    the higher of in and out, over 5-minute samples across the days it was
    live in the month, held to its burst limit. Each Mbps above the commit
    is billed at the offering's burst rate. This is measured the way the
    month is billed. For the current month it is the figure so far.

    `period` is a month, `YYYY-MM`, one of the last 13. It defaults to this
    month. Months follow the bill's calendar, Brisbane time. Any other value
    is `422`.

    A service we have not set up yet answers `409`. If traffic cannot be
    read just then, the answer is `503`. Try again shortly.

    Args:
        service_number (str):
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTransitTrafficResponse200]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
period=period,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    service_number: str,
    *,
    client: AuthenticatedClient,
    period: str | Unset = UNSET,

) -> Error | GetTransitTrafficResponse200 | None:
    """ Get IP Transit Traffic

     >**Required Scope(s):** transit:read

    One month's traffic on the service: hourly averages in and out, and the
    95th percentile. A burstable service is billed on the 95th percentile:
    the higher of in and out, over 5-minute samples across the days it was
    live in the month, held to its burst limit. Each Mbps above the commit
    is billed at the offering's burst rate. This is measured the way the
    month is billed. For the current month it is the figure so far.

    `period` is a month, `YYYY-MM`, one of the last 13. It defaults to this
    month. Months follow the bill's calendar, Brisbane time. Any other value
    is `422`.

    A service we have not set up yet answers `409`. If traffic cannot be
    read just then, the answer is `503`. Try again shortly.

    Args:
        service_number (str):
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTransitTrafficResponse200
     """


    return (await asyncio_detailed(
        service_number=service_number,
client=client,
period=period,

    )).parsed
