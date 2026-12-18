from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_outages_for_service_response_200 import GetOutagesForServiceResponse200
from typing import cast



def _get_kwargs(
    service_ref: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/outage/service/{service_ref}".format(service_ref=quote(str(service_ref), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetOutagesForServiceResponse200 | None:
    if response.status_code == 200:
        response_200 = GetOutagesForServiceResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetOutagesForServiceResponse200]:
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

) -> Response[Error | GetOutagesForServiceResponse200]:
    """ List known Outages for a Service

     >**Required Scope(s):** data:read

    The list includes:

     - Current Outages

     - Future Outages

     - Recent Outages (last 7 days only)

    It covers outages declared against the service itself, and outages on the
    POI the service is delivered through.

    Args:
        service_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetOutagesForServiceResponse200]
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

) -> Error | GetOutagesForServiceResponse200 | None:
    """ List known Outages for a Service

     >**Required Scope(s):** data:read

    The list includes:

     - Current Outages

     - Future Outages

     - Recent Outages (last 7 days only)

    It covers outages declared against the service itself, and outages on the
    POI the service is delivered through.

    Args:
        service_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetOutagesForServiceResponse200
     """


    return sync_detailed(
        service_ref=service_ref,
client=client,

    ).parsed

async def asyncio_detailed(
    service_ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetOutagesForServiceResponse200]:
    """ List known Outages for a Service

     >**Required Scope(s):** data:read

    The list includes:

     - Current Outages

     - Future Outages

     - Recent Outages (last 7 days only)

    It covers outages declared against the service itself, and outages on the
    POI the service is delivered through.

    Args:
        service_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetOutagesForServiceResponse200]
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

) -> Error | GetOutagesForServiceResponse200 | None:
    """ List known Outages for a Service

     >**Required Scope(s):** data:read

    The list includes:

     - Current Outages

     - Future Outages

     - Recent Outages (last 7 days only)

    It covers outages declared against the service itself, and outages on the
    POI the service is delivered through.

    Args:
        service_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetOutagesForServiceResponse200
     """


    return (await asyncio_detailed(
        service_ref=service_ref,
client=client,

    )).parsed
