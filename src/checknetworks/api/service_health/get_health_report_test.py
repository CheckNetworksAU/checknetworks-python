from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_health_report_test_response_200 import GetHealthReportTestResponse200
from typing import cast



def _get_kwargs(
    hr_id: str,
    test_ref: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/service_health/report/{hr_id}/tests/{test_ref}".format(hr_id=quote(str(hr_id), safe=""),test_ref=quote(str(test_ref), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetHealthReportTestResponse200 | None:
    if response.status_code == 200:
        response_200 = GetHealthReportTestResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetHealthReportTestResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    hr_id: str,
    test_ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetHealthReportTestResponse200]:
    """ Get Service Health Test

     Returns the details of a Service Health Test for a Service Health Record.
    We fetch the results of each test a report links in `relatedServiceTest`
    when the report completes, and serve them from then on. A test we have not
    fetched yet answers 404.

    Args:
        hr_id (str):
        test_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetHealthReportTestResponse200]
     """


    kwargs = _get_kwargs(
        hr_id=hr_id,
test_ref=test_ref,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    hr_id: str,
    test_ref: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetHealthReportTestResponse200 | None:
    """ Get Service Health Test

     Returns the details of a Service Health Test for a Service Health Record.
    We fetch the results of each test a report links in `relatedServiceTest`
    when the report completes, and serve them from then on. A test we have not
    fetched yet answers 404.

    Args:
        hr_id (str):
        test_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetHealthReportTestResponse200
     """


    return sync_detailed(
        hr_id=hr_id,
test_ref=test_ref,
client=client,

    ).parsed

async def asyncio_detailed(
    hr_id: str,
    test_ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetHealthReportTestResponse200]:
    """ Get Service Health Test

     Returns the details of a Service Health Test for a Service Health Record.
    We fetch the results of each test a report links in `relatedServiceTest`
    when the report completes, and serve them from then on. A test we have not
    fetched yet answers 404.

    Args:
        hr_id (str):
        test_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetHealthReportTestResponse200]
     """


    kwargs = _get_kwargs(
        hr_id=hr_id,
test_ref=test_ref,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    hr_id: str,
    test_ref: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetHealthReportTestResponse200 | None:
    """ Get Service Health Test

     Returns the details of a Service Health Test for a Service Health Record.
    We fetch the results of each test a report links in `relatedServiceTest`
    when the report completes, and serve them from then on. A test we have not
    fetched yet answers 404.

    Args:
        hr_id (str):
        test_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetHealthReportTestResponse200
     """


    return (await asyncio_detailed(
        hr_id=hr_id,
test_ref=test_ref,
client=client,

    )).parsed
