from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.opticomm_service_health import OpticommServiceHealth
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    service_ref: str,
    *,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["page"] = page

    params["perPage"] = per_page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/opticomm/service_health/service/{service_ref}".format(service_ref=quote(str(service_ref), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | list[OpticommServiceHealth] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = OpticommServiceHealth.from_dict(response_200_item_data)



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | list[OpticommServiceHealth]]:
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
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | list[OpticommServiceHealth]]:
    """ List Health Requests for a Service

     >**Required Scope(s):** data:read

    Lists the service's health requests, newest first. This is an extension
    we add. The carrier has no read, and sends reports only by callback.
    Each entry wraps the carrier's own report from the latest callback.

    The body is a bare array, as the carrier's reads are. So the page comes
    in headers: `X-Total-Count`, `X-Page` and `X-Per-Page`.

    Args:
        service_ref (str):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[OpticommServiceHealth]]
     """


    kwargs = _get_kwargs(
        service_ref=service_ref,
page=page,
per_page=per_page,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    service_ref: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | list[OpticommServiceHealth] | None:
    """ List Health Requests for a Service

     >**Required Scope(s):** data:read

    Lists the service's health requests, newest first. This is an extension
    we add. The carrier has no read, and sends reports only by callback.
    Each entry wraps the carrier's own report from the latest callback.

    The body is a bare array, as the carrier's reads are. So the page comes
    in headers: `X-Total-Count`, `X-Page` and `X-Per-Page`.

    Args:
        service_ref (str):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[OpticommServiceHealth]
     """


    return sync_detailed(
        service_ref=service_ref,
client=client,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    service_ref: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | list[OpticommServiceHealth]]:
    """ List Health Requests for a Service

     >**Required Scope(s):** data:read

    Lists the service's health requests, newest first. This is an extension
    we add. The carrier has no read, and sends reports only by callback.
    Each entry wraps the carrier's own report from the latest callback.

    The body is a bare array, as the carrier's reads are. So the page comes
    in headers: `X-Total-Count`, `X-Page` and `X-Per-Page`.

    Args:
        service_ref (str):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[OpticommServiceHealth]]
     """


    kwargs = _get_kwargs(
        service_ref=service_ref,
page=page,
per_page=per_page,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    service_ref: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | list[OpticommServiceHealth] | None:
    """ List Health Requests for a Service

     >**Required Scope(s):** data:read

    Lists the service's health requests, newest first. This is an extension
    we add. The carrier has no read, and sends reports only by callback.
    Each entry wraps the carrier's own report from the latest callback.

    The body is a bare array, as the carrier's reads are. So the page comes
    in headers: `X-Total-Count`, `X-Page` and `X-Per-Page`.

    Args:
        service_ref (str):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[OpticommServiceHealth]
     """


    return (await asyncio_detailed(
        service_ref=service_ref,
client=client,
page=page,
per_page=per_page,

    )).parsed
