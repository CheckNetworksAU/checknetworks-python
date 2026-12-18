from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.search_xero_contacts_response_200 import SearchXeroContactsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    search: str | Unset = UNSET,
    page: int | Unset = 1,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["search"] = search

    params["page"] = page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/integrations/xero/contacts",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SearchXeroContactsResponse200 | None:
    if response.status_code == 200:
        response_200 = SearchXeroContactsResponse200.from_dict(response.json())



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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SearchXeroContactsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    search: str | Unset = UNSET,
    page: int | Unset = 1,

) -> Response[Error | SearchXeroContactsResponse200]:
    """ Search Xero Contacts

     >**Required Scope(s):** integrations:read

    Contacts in your Xero organisation, to link an end user to. With
    `search`, you get the contacts whose name matches. Without it, you get a
    page of 100 in name order. `endUser` names the end user already linked to
    a contact.

    The call answers `409` while the account has no working Xero connection.
    It answers `502` when we cannot read Xero just now.

    Args:
        search (str | Unset):
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SearchXeroContactsResponse200]
     """


    kwargs = _get_kwargs(
        search=search,
page=page,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    search: str | Unset = UNSET,
    page: int | Unset = 1,

) -> Error | SearchXeroContactsResponse200 | None:
    """ Search Xero Contacts

     >**Required Scope(s):** integrations:read

    Contacts in your Xero organisation, to link an end user to. With
    `search`, you get the contacts whose name matches. Without it, you get a
    page of 100 in name order. `endUser` names the end user already linked to
    a contact.

    The call answers `409` while the account has no working Xero connection.
    It answers `502` when we cannot read Xero just now.

    Args:
        search (str | Unset):
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SearchXeroContactsResponse200
     """


    return sync_detailed(
        client=client,
search=search,
page=page,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    search: str | Unset = UNSET,
    page: int | Unset = 1,

) -> Response[Error | SearchXeroContactsResponse200]:
    """ Search Xero Contacts

     >**Required Scope(s):** integrations:read

    Contacts in your Xero organisation, to link an end user to. With
    `search`, you get the contacts whose name matches. Without it, you get a
    page of 100 in name order. `endUser` names the end user already linked to
    a contact.

    The call answers `409` while the account has no working Xero connection.
    It answers `502` when we cannot read Xero just now.

    Args:
        search (str | Unset):
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SearchXeroContactsResponse200]
     """


    kwargs = _get_kwargs(
        search=search,
page=page,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    search: str | Unset = UNSET,
    page: int | Unset = 1,

) -> Error | SearchXeroContactsResponse200 | None:
    """ Search Xero Contacts

     >**Required Scope(s):** integrations:read

    Contacts in your Xero organisation, to link an end user to. With
    `search`, you get the contacts whose name matches. Without it, you get a
    page of 100 in name order. `endUser` names the end user already linked to
    a contact.

    The call answers `409` while the account has no working Xero connection.
    It answers `502` when we cannot read Xero just now.

    Args:
        search (str | Unset):
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SearchXeroContactsResponse200
     """


    return (await asyncio_detailed(
        client=client,
search=search,
page=page,

    )).parsed
