from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_own_api_key_response_200 import GetOwnApiKeyResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/api-keys/self",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetOwnApiKeyResponse200 | None:
    if response.status_code == 200:
        response_200 = GetOwnApiKeyResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetOwnApiKeyResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetOwnApiKeyResponse200]:
    """ Get This API Key

     >**Required Scope(s):** none. Any key's token reads that key. An OAuth
    app's token has no key here and gets 404.

    Returns the key the calling token belongs to. You get its name, scopes, IP
    allowlist and end date. While a rotation's overlap runs, you also get when
    the old secret stops working. You never get a secret, and never another
    key.

    A key belongs to your account, not to the user who made it. It keeps
    working when that user leaves or changes role. An Owner or Admin creates,
    rescopes and revokes keys under API Keys in the portal.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetOwnApiKeyResponse200]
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

) -> Error | GetOwnApiKeyResponse200 | None:
    """ Get This API Key

     >**Required Scope(s):** none. Any key's token reads that key. An OAuth
    app's token has no key here and gets 404.

    Returns the key the calling token belongs to. You get its name, scopes, IP
    allowlist and end date. While a rotation's overlap runs, you also get when
    the old secret stops working. You never get a secret, and never another
    key.

    A key belongs to your account, not to the user who made it. It keeps
    working when that user leaves or changes role. An Owner or Admin creates,
    rescopes and revokes keys under API Keys in the portal.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetOwnApiKeyResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetOwnApiKeyResponse200]:
    """ Get This API Key

     >**Required Scope(s):** none. Any key's token reads that key. An OAuth
    app's token has no key here and gets 404.

    Returns the key the calling token belongs to. You get its name, scopes, IP
    allowlist and end date. While a rotation's overlap runs, you also get when
    the old secret stops working. You never get a secret, and never another
    key.

    A key belongs to your account, not to the user who made it. It keeps
    working when that user leaves or changes role. An Owner or Admin creates,
    rescopes and revokes keys under API Keys in the portal.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetOwnApiKeyResponse200]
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

) -> Error | GetOwnApiKeyResponse200 | None:
    """ Get This API Key

     >**Required Scope(s):** none. Any key's token reads that key. An OAuth
    app's token has no key here and gets 404.

    Returns the key the calling token belongs to. You get its name, scopes, IP
    allowlist and end date. While a rotation's overlap runs, you also get when
    the old secret stops working. You never get a secret, and never another
    key.

    A key belongs to your account, not to the user who made it. It keeps
    working when that user leaves or changes role. An Owner or Admin creates,
    rescopes and revokes keys under API Keys in the portal.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetOwnApiKeyResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
