from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_transit_blackholes_response_200 import ListTransitBlackholesResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    service_number: str,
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
        "url": "/transit/services/{service_number}/blackholes".format(service_number=quote(str(service_number), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ListTransitBlackholesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListTransitBlackholesResponse200.from_dict(response.json())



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

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ListTransitBlackholesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    service_number: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListTransitBlackholesResponse200]:
    """ List Blackholes (Not Available Yet)

     **Not available yet.** IP transit is not offered by API yet. This
    endpoint answers `404`, and `transit:read` cannot be granted until it is.

    >**Required Scope(s):** transit:read

    Returns the blackholes in force on an IP transit service, oldest first,
    paged like every list. It includes any that Check Networks placed on the
    service's addresses (`placedBy` is `staff`). Those count toward the
    service's limit, and only Check Networks can release them.

    Args:
        service_number (str):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListTransitBlackholesResponse200]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
page=page,
per_page=per_page,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    service_number: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListTransitBlackholesResponse200 | None:
    """ List Blackholes (Not Available Yet)

     **Not available yet.** IP transit is not offered by API yet. This
    endpoint answers `404`, and `transit:read` cannot be granted until it is.

    >**Required Scope(s):** transit:read

    Returns the blackholes in force on an IP transit service, oldest first,
    paged like every list. It includes any that Check Networks placed on the
    service's addresses (`placedBy` is `staff`). Those count toward the
    service's limit, and only Check Networks can release them.

    Args:
        service_number (str):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListTransitBlackholesResponse200
     """


    return sync_detailed(
        service_number=service_number,
client=client,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    service_number: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListTransitBlackholesResponse200]:
    """ List Blackholes (Not Available Yet)

     **Not available yet.** IP transit is not offered by API yet. This
    endpoint answers `404`, and `transit:read` cannot be granted until it is.

    >**Required Scope(s):** transit:read

    Returns the blackholes in force on an IP transit service, oldest first,
    paged like every list. It includes any that Check Networks placed on the
    service's addresses (`placedBy` is `staff`). Those count toward the
    service's limit, and only Check Networks can release them.

    Args:
        service_number (str):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListTransitBlackholesResponse200]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
page=page,
per_page=per_page,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    service_number: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListTransitBlackholesResponse200 | None:
    """ List Blackholes (Not Available Yet)

     **Not available yet.** IP transit is not offered by API yet. This
    endpoint answers `404`, and `transit:read` cannot be granted until it is.

    >**Required Scope(s):** transit:read

    Returns the blackholes in force on an IP transit service, oldest first,
    paged like every list. It includes any that Check Networks placed on the
    service's addresses (`placedBy` is `staff`). Those count toward the
    service's limit, and only Check Networks can release them.

    Args:
        service_number (str):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListTransitBlackholesResponse200
     """


    return (await asyncio_detailed(
        service_number=service_number,
client=client,
page=page,
per_page=per_page,

    )).parsed
