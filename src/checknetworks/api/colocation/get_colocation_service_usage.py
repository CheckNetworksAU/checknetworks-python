from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_colocation_service_usage_response_200 import GetColocationServiceUsageResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    period: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["period"] = period


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/colocation/services/{id}/usage".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetColocationServiceUsageResponse200 | None:
    if response.status_code == 200:
        response_200 = GetColocationServiceUsageResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetColocationServiceUsageResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    period: str | Unset = UNSET,

) -> Response[Error | GetColocationServiceUsageResponse200]:
    """ Read a colocation service's usage

     >**Required Scope(s):** colocation:read

    One month's data use on one of your colocation services: the bytes in
    and out of its included transit each day, their total, and the 95th
    percentile of its throughput. They are the figures My Colocation shows
    in the portal.

    We measure it each night for the day before, on our border. In is
    traffic to your rack, and out is traffic from it. The 95th percentile
    is the higher of in and out over 5-minute samples. It covers the days
    the service was live in the month, up to the last day measured.
    `coverage` is the share of those 5-minute samples we hold. Traffic
    across a cross-connect to another network does not pass our border, so
    it is not counted.

    `period` is a month, `YYYY-MM`, one of the last 13. It defaults to this
    month, which holds the days so far. Months follow the bill's calendar,
    Brisbane time. Any other value is `422`. A month with nothing measured,
    such as one before the service was live, has no days and zero bytes.
    Another account's service answers `404`.

    Power drawn will join `data` beside it once it is measured.

    In the sandbox nothing is measured, so every month is empty.

    Args:
        id (UUID):
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetColocationServiceUsageResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
period=period,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    period: str | Unset = UNSET,

) -> Error | GetColocationServiceUsageResponse200 | None:
    """ Read a colocation service's usage

     >**Required Scope(s):** colocation:read

    One month's data use on one of your colocation services: the bytes in
    and out of its included transit each day, their total, and the 95th
    percentile of its throughput. They are the figures My Colocation shows
    in the portal.

    We measure it each night for the day before, on our border. In is
    traffic to your rack, and out is traffic from it. The 95th percentile
    is the higher of in and out over 5-minute samples. It covers the days
    the service was live in the month, up to the last day measured.
    `coverage` is the share of those 5-minute samples we hold. Traffic
    across a cross-connect to another network does not pass our border, so
    it is not counted.

    `period` is a month, `YYYY-MM`, one of the last 13. It defaults to this
    month, which holds the days so far. Months follow the bill's calendar,
    Brisbane time. Any other value is `422`. A month with nothing measured,
    such as one before the service was live, has no days and zero bytes.
    Another account's service answers `404`.

    Power drawn will join `data` beside it once it is measured.

    In the sandbox nothing is measured, so every month is empty.

    Args:
        id (UUID):
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetColocationServiceUsageResponse200
     """


    return sync_detailed(
        id=id,
client=client,
period=period,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    period: str | Unset = UNSET,

) -> Response[Error | GetColocationServiceUsageResponse200]:
    """ Read a colocation service's usage

     >**Required Scope(s):** colocation:read

    One month's data use on one of your colocation services: the bytes in
    and out of its included transit each day, their total, and the 95th
    percentile of its throughput. They are the figures My Colocation shows
    in the portal.

    We measure it each night for the day before, on our border. In is
    traffic to your rack, and out is traffic from it. The 95th percentile
    is the higher of in and out over 5-minute samples. It covers the days
    the service was live in the month, up to the last day measured.
    `coverage` is the share of those 5-minute samples we hold. Traffic
    across a cross-connect to another network does not pass our border, so
    it is not counted.

    `period` is a month, `YYYY-MM`, one of the last 13. It defaults to this
    month, which holds the days so far. Months follow the bill's calendar,
    Brisbane time. Any other value is `422`. A month with nothing measured,
    such as one before the service was live, has no days and zero bytes.
    Another account's service answers `404`.

    Power drawn will join `data` beside it once it is measured.

    In the sandbox nothing is measured, so every month is empty.

    Args:
        id (UUID):
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetColocationServiceUsageResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
period=period,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    period: str | Unset = UNSET,

) -> Error | GetColocationServiceUsageResponse200 | None:
    """ Read a colocation service's usage

     >**Required Scope(s):** colocation:read

    One month's data use on one of your colocation services: the bytes in
    and out of its included transit each day, their total, and the 95th
    percentile of its throughput. They are the figures My Colocation shows
    in the portal.

    We measure it each night for the day before, on our border. In is
    traffic to your rack, and out is traffic from it. The 95th percentile
    is the higher of in and out over 5-minute samples. It covers the days
    the service was live in the month, up to the last day measured.
    `coverage` is the share of those 5-minute samples we hold. Traffic
    across a cross-connect to another network does not pass our border, so
    it is not counted.

    `period` is a month, `YYYY-MM`, one of the last 13. It defaults to this
    month, which holds the days so far. Months follow the bill's calendar,
    Brisbane time. Any other value is `422`. A month with nothing measured,
    such as one before the service was live, has no days and zero bytes.
    Another account's service answers `404`.

    Power drawn will join `data` beside it once it is measured.

    In the sandbox nothing is measured, so every month is empty.

    Args:
        id (UUID):
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetColocationServiceUsageResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
period=period,

    )).parsed
