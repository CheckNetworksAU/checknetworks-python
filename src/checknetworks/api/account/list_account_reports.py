from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_account_reports_response_200 import ListAccountReportsResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/reports",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListAccountReportsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListAccountReportsResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListAccountReportsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | ListAccountReportsResponse200]:
    """ List Reports

     >**Required Scope(s):** billing:read

    Returns the business reports you can run. They are the ones on the Reports
    page of the Wholesale Portal. Run one with
    [Get Report](#tag/Account/operation/get_account_report). A report that
    `takesPeriod` is worked out over a date window. The others are as at now.

    `gst_summary` is not listed while your PSA bills your end users (see Set
    Who Bills): your PSA holds your GST records then.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAccountReportsResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,

) -> Error | ListAccountReportsResponse200 | None:
    """ List Reports

     >**Required Scope(s):** billing:read

    Returns the business reports you can run. They are the ones on the Reports
    page of the Wholesale Portal. Run one with
    [Get Report](#tag/Account/operation/get_account_report). A report that
    `takesPeriod` is worked out over a date window. The others are as at now.

    `gst_summary` is not listed while your PSA bills your end users (see Set
    Who Bills): your PSA holds your GST records then.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAccountReportsResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | ListAccountReportsResponse200]:
    """ List Reports

     >**Required Scope(s):** billing:read

    Returns the business reports you can run. They are the ones on the Reports
    page of the Wholesale Portal. Run one with
    [Get Report](#tag/Account/operation/get_account_report). A report that
    `takesPeriod` is worked out over a date window. The others are as at now.

    `gst_summary` is not listed while your PSA bills your end users (see Set
    Who Bills): your PSA holds your GST records then.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAccountReportsResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,

) -> Error | ListAccountReportsResponse200 | None:
    """ List Reports

     >**Required Scope(s):** billing:read

    Returns the business reports you can run. They are the ones on the Reports
    page of the Wholesale Portal. Run one with
    [Get Report](#tag/Account/operation/get_account_report). A report that
    `takesPeriod` is worked out over a date window. The others are as at now.

    `gst_summary` is not listed while your PSA bills your end users (see Set
    Who Bills): your PSA holds your GST records then.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAccountReportsResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
