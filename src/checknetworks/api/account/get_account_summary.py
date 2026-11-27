from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_account_summary_response_200 import GetAccountSummaryResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    end_user: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["endUser"] = end_user


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/summary",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetAccountSummaryResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAccountSummaryResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetAccountSummaryResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    end_user: str | Unset = UNSET,

) -> Response[Error | GetAccountSummaryResponse200]:
    """ Get Account Summary

     >**Required Scope(s):** account:read

    The figures on your portal dashboard in one call: how many trunks, numbers
    and data services you have, how many orders, tickets and outages are open,
    and what needs you. The numbers are the dashboard's own, from the same reads.

    `needsAttention` lists only the groups with something in them. Each entry's
    `link` opens the list filtered to exactly the rows it counted, or is null
    where there is no API list for that group yet.

    `endUser` (an end user's number) narrows every figure to that end user's
    services, orders and tickets. Outages affect the whole network, so
    `openOutages` is your account's either way, and the port groups, which
    belong to your account, are left out.

    Args:
        end_user (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountSummaryResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    end_user: str | Unset = UNSET,

) -> Error | GetAccountSummaryResponse200 | None:
    """ Get Account Summary

     >**Required Scope(s):** account:read

    The figures on your portal dashboard in one call: how many trunks, numbers
    and data services you have, how many orders, tickets and outages are open,
    and what needs you. The numbers are the dashboard's own, from the same reads.

    `needsAttention` lists only the groups with something in them. Each entry's
    `link` opens the list filtered to exactly the rows it counted, or is null
    where there is no API list for that group yet.

    `endUser` (an end user's number) narrows every figure to that end user's
    services, orders and tickets. Outages affect the whole network, so
    `openOutages` is your account's either way, and the port groups, which
    belong to your account, are left out.

    Args:
        end_user (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountSummaryResponse200
     """


    return sync_detailed(
        client=client,
end_user=end_user,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    end_user: str | Unset = UNSET,

) -> Response[Error | GetAccountSummaryResponse200]:
    """ Get Account Summary

     >**Required Scope(s):** account:read

    The figures on your portal dashboard in one call: how many trunks, numbers
    and data services you have, how many orders, tickets and outages are open,
    and what needs you. The numbers are the dashboard's own, from the same reads.

    `needsAttention` lists only the groups with something in them. Each entry's
    `link` opens the list filtered to exactly the rows it counted, or is null
    where there is no API list for that group yet.

    `endUser` (an end user's number) narrows every figure to that end user's
    services, orders and tickets. Outages affect the whole network, so
    `openOutages` is your account's either way, and the port groups, which
    belong to your account, are left out.

    Args:
        end_user (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountSummaryResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    end_user: str | Unset = UNSET,

) -> Error | GetAccountSummaryResponse200 | None:
    """ Get Account Summary

     >**Required Scope(s):** account:read

    The figures on your portal dashboard in one call: how many trunks, numbers
    and data services you have, how many orders, tickets and outages are open,
    and what needs you. The numbers are the dashboard's own, from the same reads.

    `needsAttention` lists only the groups with something in them. Each entry's
    `link` opens the list filtered to exactly the rows it counted, or is null
    where there is no API list for that group yet.

    `endUser` (an end user's number) narrows every figure to that end user's
    services, orders and tickets. Outages affect the whole network, so
    `openOutages` is your account's either way, and the port groups, which
    belong to your account, are left out.

    Args:
        end_user (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountSummaryResponse200
     """


    return (await asyncio_detailed(
        client=client,
end_user=end_user,

    )).parsed
