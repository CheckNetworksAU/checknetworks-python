from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.opticomm_service_health import OpticommServiceHealth
from typing import cast



def _get_kwargs(
    service_ref: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/opticomm/service_health/service/{service_ref}/latest".format(service_ref=quote(str(service_ref), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | OpticommServiceHealth | None:
    if response.status_code == 200:
        response_200 = OpticommServiceHealth.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | OpticommServiceHealth]:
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

) -> Response[Error | OpticommServiceHealth]:
    """ Return the Latest Health Request for a Service

     >**Required Scope(s):** data:read

    Returns the service's most recent health request, wrapping the carrier's
    own report from the latest callback. It is 404 when no health checks
    have been run for the service.

    Args:
        service_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OpticommServiceHealth]
     """


    kwargs = _get_kwargs(
        service_ref=service_ref,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    service_ref: str,
    *,
    client: AuthenticatedClient,

) -> Error | OpticommServiceHealth | None:
    """ Return the Latest Health Request for a Service

     >**Required Scope(s):** data:read

    Returns the service's most recent health request, wrapping the carrier's
    own report from the latest callback. It is 404 when no health checks
    have been run for the service.

    Args:
        service_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OpticommServiceHealth
     """


    return sync_detailed(
        service_ref=service_ref,
client=client,

    ).parsed

async def asyncio_detailed(
    service_ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | OpticommServiceHealth]:
    """ Return the Latest Health Request for a Service

     >**Required Scope(s):** data:read

    Returns the service's most recent health request, wrapping the carrier's
    own report from the latest callback. It is 404 when no health checks
    have been run for the service.

    Args:
        service_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OpticommServiceHealth]
     """


    kwargs = _get_kwargs(
        service_ref=service_ref,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    service_ref: str,
    *,
    client: AuthenticatedClient,

) -> Error | OpticommServiceHealth | None:
    """ Return the Latest Health Request for a Service

     >**Required Scope(s):** data:read

    Returns the service's most recent health request, wrapping the carrier's
    own report from the latest callback. It is 404 when no health checks
    have been run for the service.

    Args:
        service_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OpticommServiceHealth
     """


    return (await asyncio_detailed(
        service_ref=service_ref,
client=client,

    )).parsed
