from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_account_allowed_countries_response_200 import GetAccountAllowedCountriesResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/allowed-countries",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetAccountAllowedCountriesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAccountAllowedCountriesResponse200.from_dict(response.json())



        return response_200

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetAccountAllowedCountriesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetAccountAllowedCountriesResponse200]:
    """ Get Allowed Countries

     >**Required Scope(s):** voice:read

    Returns your account's list of countries its SIP trunks may call when
    `International` is in their calling permissions. Every trunk follows it
    unless the trunk has its own `allowedCountries`. A new trunk follows it
    too. An account that has never set a list allows every country.

    The list applies to international calls only. Calls to Australia and New
    Zealand follow each trunk's calling permissions. High-risk destinations
    stay blocked whatever the list says. 000 always connects. New Zealand is
    not in the list. A call to it is `NZMobile` or `NZNational`, never
    international. To stop those calls, take them out of a trunk's
    `callingPermissions`.

    `callingCeiling` is the most Check Networks lets your account call: the
    calling permissions your trunks and lines may hold and the countries a
    list may name. Anything outside it is a `422` wherever you set it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountAllowedCountriesResponse200]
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

) -> Error | GetAccountAllowedCountriesResponse200 | None:
    """ Get Allowed Countries

     >**Required Scope(s):** voice:read

    Returns your account's list of countries its SIP trunks may call when
    `International` is in their calling permissions. Every trunk follows it
    unless the trunk has its own `allowedCountries`. A new trunk follows it
    too. An account that has never set a list allows every country.

    The list applies to international calls only. Calls to Australia and New
    Zealand follow each trunk's calling permissions. High-risk destinations
    stay blocked whatever the list says. 000 always connects. New Zealand is
    not in the list. A call to it is `NZMobile` or `NZNational`, never
    international. To stop those calls, take them out of a trunk's
    `callingPermissions`.

    `callingCeiling` is the most Check Networks lets your account call: the
    calling permissions your trunks and lines may hold and the countries a
    list may name. Anything outside it is a `422` wherever you set it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountAllowedCountriesResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetAccountAllowedCountriesResponse200]:
    """ Get Allowed Countries

     >**Required Scope(s):** voice:read

    Returns your account's list of countries its SIP trunks may call when
    `International` is in their calling permissions. Every trunk follows it
    unless the trunk has its own `allowedCountries`. A new trunk follows it
    too. An account that has never set a list allows every country.

    The list applies to international calls only. Calls to Australia and New
    Zealand follow each trunk's calling permissions. High-risk destinations
    stay blocked whatever the list says. 000 always connects. New Zealand is
    not in the list. A call to it is `NZMobile` or `NZNational`, never
    international. To stop those calls, take them out of a trunk's
    `callingPermissions`.

    `callingCeiling` is the most Check Networks lets your account call: the
    calling permissions your trunks and lines may hold and the countries a
    list may name. Anything outside it is a `422` wherever you set it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountAllowedCountriesResponse200]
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

) -> Error | GetAccountAllowedCountriesResponse200 | None:
    """ Get Allowed Countries

     >**Required Scope(s):** voice:read

    Returns your account's list of countries its SIP trunks may call when
    `International` is in their calling permissions. Every trunk follows it
    unless the trunk has its own `allowedCountries`. A new trunk follows it
    too. An account that has never set a list allows every country.

    The list applies to international calls only. Calls to Australia and New
    Zealand follow each trunk's calling permissions. High-risk destinations
    stay blocked whatever the list says. 000 always connects. New Zealand is
    not in the list. A call to it is `NZMobile` or `NZNational`, never
    international. To stop those calls, take them out of a trunk's
    `callingPermissions`.

    `callingCeiling` is the most Check Networks lets your account call: the
    calling permissions your trunks and lines may hold and the countries a
    list may name. Anything outside it is a `422` wherever you set it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountAllowedCountriesResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
