from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_service_traffic_response_200 import GetDataServiceTrafficResponse200
from ...models.get_data_service_traffic_window import check_get_data_service_traffic_window
from ...models.get_data_service_traffic_window import GetDataServiceTrafficWindow
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    window: GetDataServiceTrafficWindow | Unset = '24h',

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_window: str | Unset = UNSET
    if not isinstance(window, Unset):
        json_window = window

    params["window"] = json_window


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/services/{ref}/traffic".format(ref=quote(str(ref), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataServiceTrafficResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataServiceTrafficResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataServiceTrafficResponse200]:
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
    window: GetDataServiceTrafficWindow | Unset = '24h',

) -> Response[Error | GetDataServiceTrafficResponse200]:
    """ Retrieve a Service's Traffic

     The service's traffic over the last 24 hours, 7 days or 30 days, as the
    portal's Throughput chart draws it: download and upload in Mbps, one
    point every `stepSeconds`, and whether the session is up now. For daily
    and monthly totals, use `GET /data/services/{ref}/usage`.

    `window` is `24h` (the default), `7d` or `30d`. Any other value is `422`.

    A service the carrier delivers at layer 3 is carried on the carrier's
    network, so we don't measure its traffic and the portal shows no chart
    for it. It answers `409`. If traffic cannot be read just then, the answer
    is `503`. Try again shortly.

    Args:
        ref (str):
        window (GetDataServiceTrafficWindow | Unset):  Default: '24h'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceTrafficResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
window=window,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ref: str,
    *,
    client: AuthenticatedClient,
    window: GetDataServiceTrafficWindow | Unset = '24h',

) -> Error | GetDataServiceTrafficResponse200 | None:
    """ Retrieve a Service's Traffic

     The service's traffic over the last 24 hours, 7 days or 30 days, as the
    portal's Throughput chart draws it: download and upload in Mbps, one
    point every `stepSeconds`, and whether the session is up now. For daily
    and monthly totals, use `GET /data/services/{ref}/usage`.

    `window` is `24h` (the default), `7d` or `30d`. Any other value is `422`.

    A service the carrier delivers at layer 3 is carried on the carrier's
    network, so we don't measure its traffic and the portal shows no chart
    for it. It answers `409`. If traffic cannot be read just then, the answer
    is `503`. Try again shortly.

    Args:
        ref (str):
        window (GetDataServiceTrafficWindow | Unset):  Default: '24h'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceTrafficResponse200
     """


    return sync_detailed(
        ref=ref,
client=client,
window=window,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    window: GetDataServiceTrafficWindow | Unset = '24h',

) -> Response[Error | GetDataServiceTrafficResponse200]:
    """ Retrieve a Service's Traffic

     The service's traffic over the last 24 hours, 7 days or 30 days, as the
    portal's Throughput chart draws it: download and upload in Mbps, one
    point every `stepSeconds`, and whether the session is up now. For daily
    and monthly totals, use `GET /data/services/{ref}/usage`.

    `window` is `24h` (the default), `7d` or `30d`. Any other value is `422`.

    A service the carrier delivers at layer 3 is carried on the carrier's
    network, so we don't measure its traffic and the portal shows no chart
    for it. It answers `409`. If traffic cannot be read just then, the answer
    is `503`. Try again shortly.

    Args:
        ref (str):
        window (GetDataServiceTrafficWindow | Unset):  Default: '24h'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceTrafficResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
window=window,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ref: str,
    *,
    client: AuthenticatedClient,
    window: GetDataServiceTrafficWindow | Unset = '24h',

) -> Error | GetDataServiceTrafficResponse200 | None:
    """ Retrieve a Service's Traffic

     The service's traffic over the last 24 hours, 7 days or 30 days, as the
    portal's Throughput chart draws it: download and upload in Mbps, one
    point every `stepSeconds`, and whether the session is up now. For daily
    and monthly totals, use `GET /data/services/{ref}/usage`.

    `window` is `24h` (the default), `7d` or `30d`. Any other value is `422`.

    A service the carrier delivers at layer 3 is carried on the carrier's
    network, so we don't measure its traffic and the portal shows no chart
    for it. It answers `409`. If traffic cannot be read just then, the answer
    is `503`. Try again shortly.

    Args:
        ref (str):
        window (GetDataServiceTrafficWindow | Unset):  Default: '24h'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceTrafficResponse200
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
window=window,

    )).parsed
