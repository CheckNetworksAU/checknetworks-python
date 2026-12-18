from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_service_diagnostics_response_200 import GetDataServiceDiagnosticsResponse200
from ...models.get_data_service_diagnostics_result_item import check_get_data_service_diagnostics_result_item
from ...models.get_data_service_diagnostics_result_item import GetDataServiceDiagnosticsResultItem
from ...models.get_data_service_diagnostics_status_item import check_get_data_service_diagnostics_status_item
from ...models.get_data_service_diagnostics_status_item import GetDataServiceDiagnosticsStatusItem
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    status: list[GetDataServiceDiagnosticsStatusItem] | Unset = UNSET,
    type_: list[str] | Unset = UNSET,
    result: list[GetDataServiceDiagnosticsResultItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_status: list[str] | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = []
        for status_item_data in status:
            status_item: str = status_item_data
            json_status.append(status_item)


    params["status"] = json_status

    json_type_: list[str] | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_


    params["type"] = json_type_

    json_result: list[str] | Unset = UNSET
    if not isinstance(result, Unset):
        json_result = []
        for result_item_data in result:
            result_item: str = result_item_data
            json_result.append(result_item)


    params["result"] = json_result

    params["page"] = page

    params["perPage"] = per_page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/services/{ref}/diagnostics".format(ref=quote(str(ref), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataServiceDiagnosticsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataServiceDiagnosticsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataServiceDiagnosticsResponse200]:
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
    status: list[GetDataServiceDiagnosticsStatusItem] | Unset = UNSET,
    type_: list[str] | Unset = UNSET,
    result: list[GetDataServiceDiagnosticsResultItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | GetDataServiceDiagnosticsResponse200]:
    """ List a Service's Line Tests

     Lists the service's line tests on either network, newest first and
    paged. Session History is not listed here. Use
    `GET /data/services/{ref}/sessions` for it.

    Args:
        ref (str):
        status (list[GetDataServiceDiagnosticsStatusItem] | Unset):
        type_ (list[str] | Unset):
        result (list[GetDataServiceDiagnosticsResultItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceDiagnosticsResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
status=status,
type_=type_,
result=result,
page=page,
per_page=per_page,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ref: str,
    *,
    client: AuthenticatedClient,
    status: list[GetDataServiceDiagnosticsStatusItem] | Unset = UNSET,
    type_: list[str] | Unset = UNSET,
    result: list[GetDataServiceDiagnosticsResultItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | GetDataServiceDiagnosticsResponse200 | None:
    """ List a Service's Line Tests

     Lists the service's line tests on either network, newest first and
    paged. Session History is not listed here. Use
    `GET /data/services/{ref}/sessions` for it.

    Args:
        ref (str):
        status (list[GetDataServiceDiagnosticsStatusItem] | Unset):
        type_ (list[str] | Unset):
        result (list[GetDataServiceDiagnosticsResultItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceDiagnosticsResponse200
     """


    return sync_detailed(
        ref=ref,
client=client,
status=status,
type_=type_,
result=result,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    status: list[GetDataServiceDiagnosticsStatusItem] | Unset = UNSET,
    type_: list[str] | Unset = UNSET,
    result: list[GetDataServiceDiagnosticsResultItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | GetDataServiceDiagnosticsResponse200]:
    """ List a Service's Line Tests

     Lists the service's line tests on either network, newest first and
    paged. Session History is not listed here. Use
    `GET /data/services/{ref}/sessions` for it.

    Args:
        ref (str):
        status (list[GetDataServiceDiagnosticsStatusItem] | Unset):
        type_ (list[str] | Unset):
        result (list[GetDataServiceDiagnosticsResultItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceDiagnosticsResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
status=status,
type_=type_,
result=result,
page=page,
per_page=per_page,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ref: str,
    *,
    client: AuthenticatedClient,
    status: list[GetDataServiceDiagnosticsStatusItem] | Unset = UNSET,
    type_: list[str] | Unset = UNSET,
    result: list[GetDataServiceDiagnosticsResultItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | GetDataServiceDiagnosticsResponse200 | None:
    """ List a Service's Line Tests

     Lists the service's line tests on either network, newest first and
    paged. Session History is not listed here. Use
    `GET /data/services/{ref}/sessions` for it.

    Args:
        ref (str):
        status (list[GetDataServiceDiagnosticsStatusItem] | Unset):
        type_ (list[str] | Unset):
        result (list[GetDataServiceDiagnosticsResultItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceDiagnosticsResponse200
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
status=status,
type_=type_,
result=result,
page=page,
per_page=per_page,

    )).parsed
