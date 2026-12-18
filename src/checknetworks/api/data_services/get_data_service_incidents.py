from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_service_incidents_include import check_get_data_service_incidents_include
from ...models.get_data_service_incidents_include import GetDataServiceIncidentsInclude
from ...models.get_data_service_incidents_response_200 import GetDataServiceIncidentsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    include: GetDataServiceIncidentsInclude | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_include: str | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = include

    params["include"] = json_include


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/services/{ref}/incidents".format(ref=quote(str(ref), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataServiceIncidentsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataServiceIncidentsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataServiceIncidentsResponse200]:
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
    include: GetDataServiceIncidentsInclude | Unset = UNSET,

) -> Response[Error | GetDataServiceIncidentsResponse200]:
    """ List a Service's Outages, Planned Work and Degradations

     Tells you whether anything is wrong at this service right now. It
    returns three lists in one answer, as your portal's service page shows
    them, on either network.

    - `outages`: the entries on our outage register that cover the service's
      address, in the shape `GET /outages` gives. Each carries what you need
      to report it. That is `cause`, `premisesAffected`, `serviceCounts` and
      `updates`. `serviceCounts` is the count of services hit by each
      affected type, and is null for a type we have no count of. `updates`
      is each update we posted on it, with its time, newest last.
    - `plannedWork`: the maintenance windows you were sent notice of whose
      area takes in the service's address. A window that names no area
      covers every service it was noticed for.
    - `degradations`: the Potential Service Degradations at the service's
      point of interconnect. The service is slower at peak, not down.

    You get open ones only by default. `include=resolved` adds those
    resolved in the last 30 days. A service with nothing on it answers three
    empty lists. Every time is UTC.

    Args:
        ref (str):
        include (GetDataServiceIncidentsInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceIncidentsResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
include=include,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ref: str,
    *,
    client: AuthenticatedClient,
    include: GetDataServiceIncidentsInclude | Unset = UNSET,

) -> Error | GetDataServiceIncidentsResponse200 | None:
    """ List a Service's Outages, Planned Work and Degradations

     Tells you whether anything is wrong at this service right now. It
    returns three lists in one answer, as your portal's service page shows
    them, on either network.

    - `outages`: the entries on our outage register that cover the service's
      address, in the shape `GET /outages` gives. Each carries what you need
      to report it. That is `cause`, `premisesAffected`, `serviceCounts` and
      `updates`. `serviceCounts` is the count of services hit by each
      affected type, and is null for a type we have no count of. `updates`
      is each update we posted on it, with its time, newest last.
    - `plannedWork`: the maintenance windows you were sent notice of whose
      area takes in the service's address. A window that names no area
      covers every service it was noticed for.
    - `degradations`: the Potential Service Degradations at the service's
      point of interconnect. The service is slower at peak, not down.

    You get open ones only by default. `include=resolved` adds those
    resolved in the last 30 days. A service with nothing on it answers three
    empty lists. Every time is UTC.

    Args:
        ref (str):
        include (GetDataServiceIncidentsInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceIncidentsResponse200
     """


    return sync_detailed(
        ref=ref,
client=client,
include=include,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    include: GetDataServiceIncidentsInclude | Unset = UNSET,

) -> Response[Error | GetDataServiceIncidentsResponse200]:
    """ List a Service's Outages, Planned Work and Degradations

     Tells you whether anything is wrong at this service right now. It
    returns three lists in one answer, as your portal's service page shows
    them, on either network.

    - `outages`: the entries on our outage register that cover the service's
      address, in the shape `GET /outages` gives. Each carries what you need
      to report it. That is `cause`, `premisesAffected`, `serviceCounts` and
      `updates`. `serviceCounts` is the count of services hit by each
      affected type, and is null for a type we have no count of. `updates`
      is each update we posted on it, with its time, newest last.
    - `plannedWork`: the maintenance windows you were sent notice of whose
      area takes in the service's address. A window that names no area
      covers every service it was noticed for.
    - `degradations`: the Potential Service Degradations at the service's
      point of interconnect. The service is slower at peak, not down.

    You get open ones only by default. `include=resolved` adds those
    resolved in the last 30 days. A service with nothing on it answers three
    empty lists. Every time is UTC.

    Args:
        ref (str):
        include (GetDataServiceIncidentsInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceIncidentsResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
include=include,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ref: str,
    *,
    client: AuthenticatedClient,
    include: GetDataServiceIncidentsInclude | Unset = UNSET,

) -> Error | GetDataServiceIncidentsResponse200 | None:
    """ List a Service's Outages, Planned Work and Degradations

     Tells you whether anything is wrong at this service right now. It
    returns three lists in one answer, as your portal's service page shows
    them, on either network.

    - `outages`: the entries on our outage register that cover the service's
      address, in the shape `GET /outages` gives. Each carries what you need
      to report it. That is `cause`, `premisesAffected`, `serviceCounts` and
      `updates`. `serviceCounts` is the count of services hit by each
      affected type, and is null for a type we have no count of. `updates`
      is each update we posted on it, with its time, newest last.
    - `plannedWork`: the maintenance windows you were sent notice of whose
      area takes in the service's address. A window that names no area
      covers every service it was noticed for.
    - `degradations`: the Potential Service Degradations at the service's
      point of interconnect. The service is slower at peak, not down.

    You get open ones only by default. `include=resolved` adds those
    resolved in the last 30 days. A service with nothing on it answers three
    empty lists. Every time is UTC.

    Args:
        ref (str):
        include (GetDataServiceIncidentsInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceIncidentsResponse200
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
include=include,

    )).parsed
