from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_account_call_rates_format import check_list_account_call_rates_format
from ...models.list_account_call_rates_format import ListAccountCallRatesFormat
from ...models.list_account_call_rates_region import check_list_account_call_rates_region
from ...models.list_account_call_rates_region import ListAccountCallRatesRegion
from ...models.list_account_call_rates_response_200 import ListAccountCallRatesResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    region: ListAccountCallRatesRegion | Unset = UNSET,
    search: str | Unset = UNSET,
    format_: ListAccountCallRatesFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_region: str | Unset = UNSET
    if not isinstance(region, Unset):
        json_region = region

    params["region"] = json_region

    params["search"] = search

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_

    params["format"] = json_format_

    params["page"] = page

    params["perPage"] = per_page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/pricing/call-rates",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ListAccountCallRatesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListAccountCallRatesResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ListAccountCallRatesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    region: ListAccountCallRatesRegion | Unset = UNSET,
    search: str | Unset = UNSET,
    format_: ListAccountCallRatesFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListAccountCallRatesResponse200]:
    """ List Call Rates

     >**Required Scope(s):** billing:read

    What you pay us per call by destination, from the rate card on your
    account, as the portal's Pricing page lists it. One row per destination
    with the dialling prefixes it covers. With no rate card, `results` is
    empty. Set `format=csv` for one row per prefix, as the portal's CSV
    export gives it.

    **Note:** This pricing is the price that you pay and should not be disclosed to customers or
    publicly.

    Args:
        region (ListAccountCallRatesRegion | Unset):
        search (str | Unset):
        format_ (ListAccountCallRatesFormat | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAccountCallRatesResponse200]
     """


    kwargs = _get_kwargs(
        region=region,
search=search,
format_=format_,
page=page,
per_page=per_page,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    region: ListAccountCallRatesRegion | Unset = UNSET,
    search: str | Unset = UNSET,
    format_: ListAccountCallRatesFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListAccountCallRatesResponse200 | None:
    """ List Call Rates

     >**Required Scope(s):** billing:read

    What you pay us per call by destination, from the rate card on your
    account, as the portal's Pricing page lists it. One row per destination
    with the dialling prefixes it covers. With no rate card, `results` is
    empty. Set `format=csv` for one row per prefix, as the portal's CSV
    export gives it.

    **Note:** This pricing is the price that you pay and should not be disclosed to customers or
    publicly.

    Args:
        region (ListAccountCallRatesRegion | Unset):
        search (str | Unset):
        format_ (ListAccountCallRatesFormat | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAccountCallRatesResponse200
     """


    return sync_detailed(
        client=client,
region=region,
search=search,
format_=format_,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    region: ListAccountCallRatesRegion | Unset = UNSET,
    search: str | Unset = UNSET,
    format_: ListAccountCallRatesFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListAccountCallRatesResponse200]:
    """ List Call Rates

     >**Required Scope(s):** billing:read

    What you pay us per call by destination, from the rate card on your
    account, as the portal's Pricing page lists it. One row per destination
    with the dialling prefixes it covers. With no rate card, `results` is
    empty. Set `format=csv` for one row per prefix, as the portal's CSV
    export gives it.

    **Note:** This pricing is the price that you pay and should not be disclosed to customers or
    publicly.

    Args:
        region (ListAccountCallRatesRegion | Unset):
        search (str | Unset):
        format_ (ListAccountCallRatesFormat | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAccountCallRatesResponse200]
     """


    kwargs = _get_kwargs(
        region=region,
search=search,
format_=format_,
page=page,
per_page=per_page,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    region: ListAccountCallRatesRegion | Unset = UNSET,
    search: str | Unset = UNSET,
    format_: ListAccountCallRatesFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListAccountCallRatesResponse200 | None:
    """ List Call Rates

     >**Required Scope(s):** billing:read

    What you pay us per call by destination, from the rate card on your
    account, as the portal's Pricing page lists it. One row per destination
    with the dialling prefixes it covers. With no rate card, `results` is
    empty. Set `format=csv` for one row per prefix, as the portal's CSV
    export gives it.

    **Note:** This pricing is the price that you pay and should not be disclosed to customers or
    publicly.

    Args:
        region (ListAccountCallRatesRegion | Unset):
        search (str | Unset):
        format_ (ListAccountCallRatesFormat | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAccountCallRatesResponse200
     """


    return (await asyncio_detailed(
        client=client,
region=region,
search=search,
format_=format_,
page=page,
per_page=per_page,

    )).parsed
