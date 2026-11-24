from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_account_response_200 import GetAccountResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetAccountResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAccountResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetAccountResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetAccountResponse200]:
    """ Get Account

     >**Required Scope(s):** account:read

    Use this endpoint to get your Account Details. This can be handy for ensuring that we have the most
    up-to-date
    details on file for you.

    The credit position (`amountOwed`, `creditLimit`, `creditUsed`, `availableCredit`,
    `creditUsedPercent`,
    and the deprecated `credit` or `balance`) and `billingEmail` in `billingDetails` are billing data:
    they
    are returned only when your token also holds **billing:read**. Without it, `billingDetails` carries
    only
    `accountType` and `currency`. The fields mean the same as on
    [Get Account Balance](#tag/Account/operation/get_account_balance).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountResponse200]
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

) -> Error | GetAccountResponse200 | None:
    """ Get Account

     >**Required Scope(s):** account:read

    Use this endpoint to get your Account Details. This can be handy for ensuring that we have the most
    up-to-date
    details on file for you.

    The credit position (`amountOwed`, `creditLimit`, `creditUsed`, `availableCredit`,
    `creditUsedPercent`,
    and the deprecated `credit` or `balance`) and `billingEmail` in `billingDetails` are billing data:
    they
    are returned only when your token also holds **billing:read**. Without it, `billingDetails` carries
    only
    `accountType` and `currency`. The fields mean the same as on
    [Get Account Balance](#tag/Account/operation/get_account_balance).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetAccountResponse200]:
    """ Get Account

     >**Required Scope(s):** account:read

    Use this endpoint to get your Account Details. This can be handy for ensuring that we have the most
    up-to-date
    details on file for you.

    The credit position (`amountOwed`, `creditLimit`, `creditUsed`, `availableCredit`,
    `creditUsedPercent`,
    and the deprecated `credit` or `balance`) and `billingEmail` in `billingDetails` are billing data:
    they
    are returned only when your token also holds **billing:read**. Without it, `billingDetails` carries
    only
    `accountType` and `currency`. The fields mean the same as on
    [Get Account Balance](#tag/Account/operation/get_account_balance).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountResponse200]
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

) -> Error | GetAccountResponse200 | None:
    """ Get Account

     >**Required Scope(s):** account:read

    Use this endpoint to get your Account Details. This can be handy for ensuring that we have the most
    up-to-date
    details on file for you.

    The credit position (`amountOwed`, `creditLimit`, `creditUsed`, `availableCredit`,
    `creditUsedPercent`,
    and the deprecated `credit` or `balance`) and `billingEmail` in `billingDetails` are billing data:
    they
    are returned only when your token also holds **billing:read**. Without it, `billingDetails` carries
    only
    `accountType` and `currency`. The fields mean the same as on
    [Get Account Balance](#tag/Account/operation/get_account_balance).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
