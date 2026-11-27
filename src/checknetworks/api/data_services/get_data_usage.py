from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_usage_network_item import check_get_data_usage_network_item
from ...models.get_data_usage_network_item import GetDataUsageNetworkItem
from ...models.get_data_usage_response_200 import GetDataUsageResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    period: str | Unset = UNSET,
    network: list[GetDataUsageNetworkItem] | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["period"] = period

    json_network: list[str] | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = []
        for network_item_data in network:
            network_item: str = network_item_data
            json_network.append(network_item)


    params["network"] = json_network

    params["endUser"] = end_user

    params["page"] = page

    params["perPage"] = per_page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/usage",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetDataUsageResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataUsageResponse200.from_dict(response.json())



        return response_200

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetDataUsageResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    period: str | Unset = UNSET,
    network: list[GetDataUsageNetworkItem] | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | GetDataUsageResponse200]:
    """ List Every Service's Usage for a Month

     Returns one month of data usage for every data service on your account,
    one row per service, paged. It gives you what you need to bill or warn
    your end users in one call, not one call per service. Each row's totals
    are the ones `GET /data/services/{ref}/usage` gives for the same month.
    We report usage and never charge for it.

    `period` is a month, `YYYY-MM`, in the last 13 months. It defaults to
    the current month, counted up to now (`complete` is false). Months
    follow your bill's calendar, as on the per-service read. A service
    disconnected before the month began has no row.

    Args:
        period (str | Unset):
        network (list[GetDataUsageNetworkItem] | Unset):
        end_user (str | Unset):  Example: 100042.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataUsageResponse200]
     """


    kwargs = _get_kwargs(
        period=period,
network=network,
end_user=end_user,
page=page,
per_page=per_page,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    period: str | Unset = UNSET,
    network: list[GetDataUsageNetworkItem] | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | GetDataUsageResponse200 | None:
    """ List Every Service's Usage for a Month

     Returns one month of data usage for every data service on your account,
    one row per service, paged. It gives you what you need to bill or warn
    your end users in one call, not one call per service. Each row's totals
    are the ones `GET /data/services/{ref}/usage` gives for the same month.
    We report usage and never charge for it.

    `period` is a month, `YYYY-MM`, in the last 13 months. It defaults to
    the current month, counted up to now (`complete` is false). Months
    follow your bill's calendar, as on the per-service read. A service
    disconnected before the month began has no row.

    Args:
        period (str | Unset):
        network (list[GetDataUsageNetworkItem] | Unset):
        end_user (str | Unset):  Example: 100042.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataUsageResponse200
     """


    return sync_detailed(
        client=client,
period=period,
network=network,
end_user=end_user,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    period: str | Unset = UNSET,
    network: list[GetDataUsageNetworkItem] | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | GetDataUsageResponse200]:
    """ List Every Service's Usage for a Month

     Returns one month of data usage for every data service on your account,
    one row per service, paged. It gives you what you need to bill or warn
    your end users in one call, not one call per service. Each row's totals
    are the ones `GET /data/services/{ref}/usage` gives for the same month.
    We report usage and never charge for it.

    `period` is a month, `YYYY-MM`, in the last 13 months. It defaults to
    the current month, counted up to now (`complete` is false). Months
    follow your bill's calendar, as on the per-service read. A service
    disconnected before the month began has no row.

    Args:
        period (str | Unset):
        network (list[GetDataUsageNetworkItem] | Unset):
        end_user (str | Unset):  Example: 100042.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataUsageResponse200]
     """


    kwargs = _get_kwargs(
        period=period,
network=network,
end_user=end_user,
page=page,
per_page=per_page,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    period: str | Unset = UNSET,
    network: list[GetDataUsageNetworkItem] | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | GetDataUsageResponse200 | None:
    """ List Every Service's Usage for a Month

     Returns one month of data usage for every data service on your account,
    one row per service, paged. It gives you what you need to bill or warn
    your end users in one call, not one call per service. Each row's totals
    are the ones `GET /data/services/{ref}/usage` gives for the same month.
    We report usage and never charge for it.

    `period` is a month, `YYYY-MM`, in the last 13 months. It defaults to
    the current month, counted up to now (`complete` is false). Months
    follow your bill's calendar, as on the per-service read. A service
    disconnected before the month began has no row.

    Args:
        period (str | Unset):
        network (list[GetDataUsageNetworkItem] | Unset):
        end_user (str | Unset):  Example: 100042.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataUsageResponse200
     """


    return (await asyncio_detailed(
        client=client,
period=period,
network=network,
end_user=end_user,
page=page,
per_page=per_page,

    )).parsed
