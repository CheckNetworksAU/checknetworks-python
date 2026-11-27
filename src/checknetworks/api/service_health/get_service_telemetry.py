from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_service_telemetry_response_200 import GetServiceTelemetryResponse200
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    service_ref: str,
    *,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_from_date: str | Unset = UNSET
    if not isinstance(from_date, Unset):
        json_from_date = from_date.isoformat()
    params["fromDate"] = json_from_date

    json_to_date: str | Unset = UNSET
    if not isinstance(to_date, Unset):
        json_to_date = to_date.isoformat()
    params["toDate"] = json_to_date


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/service_health/service/{service_ref}/telemetry".format(service_ref=quote(str(service_ref), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetServiceTelemetryResponse200 | None:
    if response.status_code == 200:
        response_200 = GetServiceTelemetryResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetServiceTelemetryResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    service_ref: str,
    *,
    client: AuthenticatedClient,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,

) -> Response[Error | GetServiceTelemetryResponse200]:
    """ Service Health Telemetry

     Retrieve the Telemetry for a Service Health Record for a given Service.
    Read live from nbn on each call, so it counts against the same rate limit
    as the other live carrier reads.

    Args:
        service_ref (str):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetServiceTelemetryResponse200]
     """


    kwargs = _get_kwargs(
        service_ref=service_ref,
from_date=from_date,
to_date=to_date,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    service_ref: str,
    *,
    client: AuthenticatedClient,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,

) -> Error | GetServiceTelemetryResponse200 | None:
    """ Service Health Telemetry

     Retrieve the Telemetry for a Service Health Record for a given Service.
    Read live from nbn on each call, so it counts against the same rate limit
    as the other live carrier reads.

    Args:
        service_ref (str):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetServiceTelemetryResponse200
     """


    return sync_detailed(
        service_ref=service_ref,
client=client,
from_date=from_date,
to_date=to_date,

    ).parsed

async def asyncio_detailed(
    service_ref: str,
    *,
    client: AuthenticatedClient,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,

) -> Response[Error | GetServiceTelemetryResponse200]:
    """ Service Health Telemetry

     Retrieve the Telemetry for a Service Health Record for a given Service.
    Read live from nbn on each call, so it counts against the same rate limit
    as the other live carrier reads.

    Args:
        service_ref (str):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetServiceTelemetryResponse200]
     """


    kwargs = _get_kwargs(
        service_ref=service_ref,
from_date=from_date,
to_date=to_date,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    service_ref: str,
    *,
    client: AuthenticatedClient,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,

) -> Error | GetServiceTelemetryResponse200 | None:
    """ Service Health Telemetry

     Retrieve the Telemetry for a Service Health Record for a given Service.
    Read live from nbn on each call, so it counts against the same rate limit
    as the other live carrier reads.

    Args:
        service_ref (str):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetServiceTelemetryResponse200
     """


    return (await asyncio_detailed(
        service_ref=service_ref,
client=client,
from_date=from_date,
to_date=to_date,

    )).parsed
