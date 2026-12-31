from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_data_networks_kind import check_list_data_networks_kind
from ...models.list_data_networks_kind import ListDataNetworksKind
from ...models.list_data_networks_response_200 import ListDataNetworksResponse200
from ...models.list_data_networks_state import check_list_data_networks_state
from ...models.list_data_networks_state import ListDataNetworksState
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    kind: ListDataNetworksKind | Unset = UNSET,
    state: ListDataNetworksState | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["page"] = page

    params["perPage"] = per_page

    params["externalRef"] = external_ref

    params["endUser"] = end_user

    json_kind: str | Unset = UNSET
    if not isinstance(kind, Unset):
        json_kind = kind

    params["kind"] = json_kind

    json_state: str | Unset = UNSET
    if not isinstance(state, Unset):
        json_state = state

    params["state"] = json_state

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/networks",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListDataNetworksResponse200 | None:
    if response.status_code == 200:
        response_200 = ListDataNetworksResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListDataNetworksResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    kind: ListDataNetworksKind | Unset = UNSET,
    state: ListDataNetworksState | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | ListDataNetworksResponse200]:
    """ List Private Networks (Not available yet)

     >**Required Scope(s):** data:read

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Lists your two-site links and many-site networks, newest first, each with
    its sites, paged like every list. Removed networks are left out unless you
    ask for them with `state`.

    Args:
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        external_ref (str | Unset):
        end_user (str | Unset):
        kind (ListDataNetworksKind | Unset):
        state (ListDataNetworksState | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListDataNetworksResponse200]
     """


    kwargs = _get_kwargs(
        page=page,
per_page=per_page,
external_ref=external_ref,
end_user=end_user,
kind=kind,
state=state,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    kind: ListDataNetworksKind | Unset = UNSET,
    state: ListDataNetworksState | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | ListDataNetworksResponse200 | None:
    """ List Private Networks (Not available yet)

     >**Required Scope(s):** data:read

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Lists your two-site links and many-site networks, newest first, each with
    its sites, paged like every list. Removed networks are left out unless you
    ask for them with `state`.

    Args:
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        external_ref (str | Unset):
        end_user (str | Unset):
        kind (ListDataNetworksKind | Unset):
        state (ListDataNetworksState | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListDataNetworksResponse200
     """


    return sync_detailed(
        client=client,
page=page,
per_page=per_page,
external_ref=external_ref,
end_user=end_user,
kind=kind,
state=state,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    kind: ListDataNetworksKind | Unset = UNSET,
    state: ListDataNetworksState | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | ListDataNetworksResponse200]:
    """ List Private Networks (Not available yet)

     >**Required Scope(s):** data:read

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Lists your two-site links and many-site networks, newest first, each with
    its sites, paged like every list. Removed networks are left out unless you
    ask for them with `state`.

    Args:
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        external_ref (str | Unset):
        end_user (str | Unset):
        kind (ListDataNetworksKind | Unset):
        state (ListDataNetworksState | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListDataNetworksResponse200]
     """


    kwargs = _get_kwargs(
        page=page,
per_page=per_page,
external_ref=external_ref,
end_user=end_user,
kind=kind,
state=state,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    kind: ListDataNetworksKind | Unset = UNSET,
    state: ListDataNetworksState | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | ListDataNetworksResponse200 | None:
    """ List Private Networks (Not available yet)

     >**Required Scope(s):** data:read

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Lists your two-site links and many-site networks, newest first, each with
    its sites, paged like every list. Removed networks are left out unless you
    ask for them with `state`.

    Args:
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        external_ref (str | Unset):
        end_user (str | Unset):
        kind (ListDataNetworksKind | Unset):
        state (ListDataNetworksState | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListDataNetworksResponse200
     """


    return (await asyncio_detailed(
        client=client,
page=page,
per_page=per_page,
external_ref=external_ref,
end_user=end_user,
kind=kind,
state=state,
brand=brand,

    )).parsed
