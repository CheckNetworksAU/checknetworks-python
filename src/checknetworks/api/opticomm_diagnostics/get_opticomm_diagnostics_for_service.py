from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.opticomm_diagnostic_test import OpticommDiagnosticTest
from typing import cast



def _get_kwargs(
    service_ref: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/opticomm/diagnostics/service/{service_ref}".format(service_ref=quote(str(service_ref), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | list[OpticommDiagnosticTest] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = OpticommDiagnosticTest.from_dict(response_200_item_data)



            response_200.append(response_200_item)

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | list[OpticommDiagnosticTest]]:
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

) -> Response[Error | list[OpticommDiagnosticTest]]:
    """ List Recent Service Tests

     >**Required Scope(s):** data:read

    Lists the service's recent diagnostic tests, newest first. This is an
    extension we add. The carrier has no read for tests, and sends results
    only by callback. Each entry wraps the carrier's own `ServiceTest`
    document from the latest callback.

    Args:
        service_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[OpticommDiagnosticTest]]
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

) -> Error | list[OpticommDiagnosticTest] | None:
    """ List Recent Service Tests

     >**Required Scope(s):** data:read

    Lists the service's recent diagnostic tests, newest first. This is an
    extension we add. The carrier has no read for tests, and sends results
    only by callback. Each entry wraps the carrier's own `ServiceTest`
    document from the latest callback.

    Args:
        service_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[OpticommDiagnosticTest]
     """


    return sync_detailed(
        service_ref=service_ref,
client=client,

    ).parsed

async def asyncio_detailed(
    service_ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | list[OpticommDiagnosticTest]]:
    """ List Recent Service Tests

     >**Required Scope(s):** data:read

    Lists the service's recent diagnostic tests, newest first. This is an
    extension we add. The carrier has no read for tests, and sends results
    only by callback. Each entry wraps the carrier's own `ServiceTest`
    document from the latest callback.

    Args:
        service_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[OpticommDiagnosticTest]]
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

) -> Error | list[OpticommDiagnosticTest] | None:
    """ List Recent Service Tests

     >**Required Scope(s):** data:read

    Lists the service's recent diagnostic tests, newest first. This is an
    extension we add. The carrier has no read for tests, and sends results
    only by callback. Each entry wraps the carrier's own `ServiceTest`
    document from the latest callback.

    Args:
        service_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[OpticommDiagnosticTest]
     """


    return (await asyncio_detailed(
        service_ref=service_ref,
client=client,

    )).parsed
