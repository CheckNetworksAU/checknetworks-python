from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_port_delegations_response_200 import ListPortDelegationsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    reference: str,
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
        "url": "/ports/{reference}/delegations".format(reference=quote(str(reference), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListPortDelegationsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListPortDelegationsResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListPortDelegationsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    reference: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListPortDelegationsResponse200]:
    """ List a Port's Delegated Steps

     >**Required Scope(s):** voice:read

    Returns every time a step of this port was handed to a person by a link,
    newest first. Each shows whether the link was used, cancelled or has
    expired.

    Args:
        reference (str):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPortDelegationsResponse200]
     """


    kwargs = _get_kwargs(
        reference=reference,
page=page,
per_page=per_page,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    reference: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListPortDelegationsResponse200 | None:
    """ List a Port's Delegated Steps

     >**Required Scope(s):** voice:read

    Returns every time a step of this port was handed to a person by a link,
    newest first. Each shows whether the link was used, cancelled or has
    expired.

    Args:
        reference (str):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPortDelegationsResponse200
     """


    return sync_detailed(
        reference=reference,
client=client,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    reference: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListPortDelegationsResponse200]:
    """ List a Port's Delegated Steps

     >**Required Scope(s):** voice:read

    Returns every time a step of this port was handed to a person by a link,
    newest first. Each shows whether the link was used, cancelled or has
    expired.

    Args:
        reference (str):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPortDelegationsResponse200]
     """


    kwargs = _get_kwargs(
        reference=reference,
page=page,
per_page=per_page,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    reference: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListPortDelegationsResponse200 | None:
    """ List a Port's Delegated Steps

     >**Required Scope(s):** voice:read

    Returns every time a step of this port was handed to a person by a link,
    newest first. Each shows whether the link was used, cancelled or has
    expired.

    Args:
        reference (str):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPortDelegationsResponse200
     """


    return (await asyncio_detailed(
        reference=reference,
client=client,
page=page,
per_page=per_page,

    )).parsed
