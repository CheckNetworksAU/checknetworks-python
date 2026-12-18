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
    test_ref: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/opticomm/diagnostics/{test_ref}".format(test_ref=quote(str(test_ref), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | OpticommDiagnosticTest | None:
    if response.status_code == 200:
        response_200 = OpticommDiagnosticTest.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | OpticommDiagnosticTest]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    test_ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | OpticommDiagnosticTest]:
    """ Return a Service Test

     >**Required Scope(s):** data:read

    Returns one diagnostic test. This is an extension we add, wrapping the
    carrier's own `ServiceTest` document from the latest callback. An
    unknown reference and another account's reference both answer 404.

    Args:
        test_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OpticommDiagnosticTest]
     """


    kwargs = _get_kwargs(
        test_ref=test_ref,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    test_ref: str,
    *,
    client: AuthenticatedClient,

) -> Error | OpticommDiagnosticTest | None:
    """ Return a Service Test

     >**Required Scope(s):** data:read

    Returns one diagnostic test. This is an extension we add, wrapping the
    carrier's own `ServiceTest` document from the latest callback. An
    unknown reference and another account's reference both answer 404.

    Args:
        test_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OpticommDiagnosticTest
     """


    return sync_detailed(
        test_ref=test_ref,
client=client,

    ).parsed

async def asyncio_detailed(
    test_ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | OpticommDiagnosticTest]:
    """ Return a Service Test

     >**Required Scope(s):** data:read

    Returns one diagnostic test. This is an extension we add, wrapping the
    carrier's own `ServiceTest` document from the latest callback. An
    unknown reference and another account's reference both answer 404.

    Args:
        test_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OpticommDiagnosticTest]
     """


    kwargs = _get_kwargs(
        test_ref=test_ref,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    test_ref: str,
    *,
    client: AuthenticatedClient,

) -> Error | OpticommDiagnosticTest | None:
    """ Return a Service Test

     >**Required Scope(s):** data:read

    Returns one diagnostic test. This is an extension we add, wrapping the
    carrier's own `ServiceTest` document from the latest callback. An
    unknown reference and another account's reference both answer 404.

    Args:
        test_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OpticommDiagnosticTest
     """


    return (await asyncio_detailed(
        test_ref=test_ref,
client=client,

    )).parsed
