from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_enterprise_ethernet_orders_response_200 import ListEnterpriseEthernetOrdersResponse200
from ...models.list_enterprise_ethernet_orders_status import check_list_enterprise_ethernet_orders_status
from ...models.list_enterprise_ethernet_orders_status import ListEnterpriseEthernetOrdersStatus
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    status: ListEnterpriseEthernetOrdersStatus | Unset = UNSET,
    quote_id: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["quoteId"] = quote_id

    params["externalRef"] = external_ref

    params["page"] = page

    params["perPage"] = per_page

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/enterprise-ethernet/orders",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListEnterpriseEthernetOrdersResponse200 | None:
    if response.status_code == 200:
        response_200 = ListEnterpriseEthernetOrdersResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListEnterpriseEthernetOrdersResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: ListEnterpriseEthernetOrdersStatus | Unset = UNSET,
    quote_id: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | ListEnterpriseEthernetOrdersResponse200]:
    """ List your Enterprise Ethernet orders

     >**Required Scope(s):** data:read

    Your NBN Enterprise Ethernet orders, newest first, as the portal's
    Enterprise Ethernet Orders page lists them. Narrow the list with `status`,
    `quoteId` or `externalRef`. A value outside its set is `422`.

    Args:
        status (ListEnterpriseEthernetOrdersStatus | Unset):
        quote_id (str | Unset):  Example: EEQ-0003442570.
        external_ref (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListEnterpriseEthernetOrdersResponse200]
     """


    kwargs = _get_kwargs(
        status=status,
quote_id=quote_id,
external_ref=external_ref,
page=page,
per_page=per_page,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    status: ListEnterpriseEthernetOrdersStatus | Unset = UNSET,
    quote_id: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | ListEnterpriseEthernetOrdersResponse200 | None:
    """ List your Enterprise Ethernet orders

     >**Required Scope(s):** data:read

    Your NBN Enterprise Ethernet orders, newest first, as the portal's
    Enterprise Ethernet Orders page lists them. Narrow the list with `status`,
    `quoteId` or `externalRef`. A value outside its set is `422`.

    Args:
        status (ListEnterpriseEthernetOrdersStatus | Unset):
        quote_id (str | Unset):  Example: EEQ-0003442570.
        external_ref (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListEnterpriseEthernetOrdersResponse200
     """


    return sync_detailed(
        client=client,
status=status,
quote_id=quote_id,
external_ref=external_ref,
page=page,
per_page=per_page,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: ListEnterpriseEthernetOrdersStatus | Unset = UNSET,
    quote_id: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | ListEnterpriseEthernetOrdersResponse200]:
    """ List your Enterprise Ethernet orders

     >**Required Scope(s):** data:read

    Your NBN Enterprise Ethernet orders, newest first, as the portal's
    Enterprise Ethernet Orders page lists them. Narrow the list with `status`,
    `quoteId` or `externalRef`. A value outside its set is `422`.

    Args:
        status (ListEnterpriseEthernetOrdersStatus | Unset):
        quote_id (str | Unset):  Example: EEQ-0003442570.
        external_ref (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListEnterpriseEthernetOrdersResponse200]
     """


    kwargs = _get_kwargs(
        status=status,
quote_id=quote_id,
external_ref=external_ref,
page=page,
per_page=per_page,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    status: ListEnterpriseEthernetOrdersStatus | Unset = UNSET,
    quote_id: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | ListEnterpriseEthernetOrdersResponse200 | None:
    """ List your Enterprise Ethernet orders

     >**Required Scope(s):** data:read

    Your NBN Enterprise Ethernet orders, newest first, as the portal's
    Enterprise Ethernet Orders page lists them. Narrow the list with `status`,
    `quoteId` or `externalRef`. A value outside its set is `422`.

    Args:
        status (ListEnterpriseEthernetOrdersStatus | Unset):
        quote_id (str | Unset):  Example: EEQ-0003442570.
        external_ref (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListEnterpriseEthernetOrdersResponse200
     """


    return (await asyncio_detailed(
        client=client,
status=status,
quote_id=quote_id,
external_ref=external_ref,
page=page,
per_page=per_page,
brand=brand,

    )).parsed
