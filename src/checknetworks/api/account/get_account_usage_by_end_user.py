from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_account_usage_by_end_user_format import check_get_account_usage_by_end_user_format
from ...models.get_account_usage_by_end_user_format import GetAccountUsageByEndUserFormat
from ...models.get_account_usage_by_end_user_response_200 import GetAccountUsageByEndUserResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    month: str | Unset = UNSET,
    format_: GetAccountUsageByEndUserFormat | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["month"] = month

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_

    params["format"] = json_format_


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/usage/by-end-user",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetAccountUsageByEndUserResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAccountUsageByEndUserResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetAccountUsageByEndUserResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    month: str | Unset = UNSET,
    format_: GetAccountUsageByEndUserFormat | Unset = UNSET,

) -> Response[Error | GetAccountUsageByEndUserResponse200]:
    """ Get Usage by End User

     >**Required Scope(s):** billing:read

    Returns one month's usage for each of your end users, in real units. It
    also shows what each has added to your bill with us so far. Every end user
    is listed alphabetically, including those with no usage. Your own services,
    the ones you have not resold to an end user, come last with
    `endUser: null`, when they have any usage. These are the Usage page's
    "Usage by End User" figures.

    The call figures are refreshed every 15 minutes, so a call can take up to
    15 minutes to count here. `asAt` is when they were last worked out.

    Set `format=csv` for the Usage page's CSV of the same table. It has units
    only.

    Args:
        month (str | Unset):  Example: 2026-11.
        format_ (GetAccountUsageByEndUserFormat | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountUsageByEndUserResponse200]
     """


    kwargs = _get_kwargs(
        month=month,
format_=format_,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    month: str | Unset = UNSET,
    format_: GetAccountUsageByEndUserFormat | Unset = UNSET,

) -> Error | GetAccountUsageByEndUserResponse200 | None:
    """ Get Usage by End User

     >**Required Scope(s):** billing:read

    Returns one month's usage for each of your end users, in real units. It
    also shows what each has added to your bill with us so far. Every end user
    is listed alphabetically, including those with no usage. Your own services,
    the ones you have not resold to an end user, come last with
    `endUser: null`, when they have any usage. These are the Usage page's
    "Usage by End User" figures.

    The call figures are refreshed every 15 minutes, so a call can take up to
    15 minutes to count here. `asAt` is when they were last worked out.

    Set `format=csv` for the Usage page's CSV of the same table. It has units
    only.

    Args:
        month (str | Unset):  Example: 2026-11.
        format_ (GetAccountUsageByEndUserFormat | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountUsageByEndUserResponse200
     """


    return sync_detailed(
        client=client,
month=month,
format_=format_,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    month: str | Unset = UNSET,
    format_: GetAccountUsageByEndUserFormat | Unset = UNSET,

) -> Response[Error | GetAccountUsageByEndUserResponse200]:
    """ Get Usage by End User

     >**Required Scope(s):** billing:read

    Returns one month's usage for each of your end users, in real units. It
    also shows what each has added to your bill with us so far. Every end user
    is listed alphabetically, including those with no usage. Your own services,
    the ones you have not resold to an end user, come last with
    `endUser: null`, when they have any usage. These are the Usage page's
    "Usage by End User" figures.

    The call figures are refreshed every 15 minutes, so a call can take up to
    15 minutes to count here. `asAt` is when they were last worked out.

    Set `format=csv` for the Usage page's CSV of the same table. It has units
    only.

    Args:
        month (str | Unset):  Example: 2026-11.
        format_ (GetAccountUsageByEndUserFormat | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountUsageByEndUserResponse200]
     """


    kwargs = _get_kwargs(
        month=month,
format_=format_,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    month: str | Unset = UNSET,
    format_: GetAccountUsageByEndUserFormat | Unset = UNSET,

) -> Error | GetAccountUsageByEndUserResponse200 | None:
    """ Get Usage by End User

     >**Required Scope(s):** billing:read

    Returns one month's usage for each of your end users, in real units. It
    also shows what each has added to your bill with us so far. Every end user
    is listed alphabetically, including those with no usage. Your own services,
    the ones you have not resold to an end user, come last with
    `endUser: null`, when they have any usage. These are the Usage page's
    "Usage by End User" figures.

    The call figures are refreshed every 15 minutes, so a call can take up to
    15 minutes to count here. `asAt` is when they were last worked out.

    Set `format=csv` for the Usage page's CSV of the same table. It has units
    only.

    Args:
        month (str | Unset):  Example: 2026-11.
        format_ (GetAccountUsageByEndUserFormat | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountUsageByEndUserResponse200
     """


    return (await asyncio_detailed(
        client=client,
month=month,
format_=format_,

    )).parsed
