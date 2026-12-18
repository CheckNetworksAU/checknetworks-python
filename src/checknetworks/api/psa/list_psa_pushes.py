from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_psa_pushes_response_200 import ListPsaPushesResponse200
from ...models.list_psa_pushes_state import check_list_psa_pushes_state
from ...models.list_psa_pushes_state import ListPsaPushesState
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    state: ListPsaPushesState | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_state: str | Unset = UNSET
    if not isinstance(state, Unset):
        json_state = state

    params["state"] = json_state

    params["page"] = page

    params["perPage"] = per_page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/integrations/psa/pushes",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListPsaPushesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListPsaPushesResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListPsaPushesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    state: ListPsaPushesState | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListPsaPushesResponse200]:
    """ List PSA Pushes

     >**Required Scope(s):** integrations:read

    The charges, invoices and credit notes sent to your PSA, newest first, each with
    what became of it. Only end users linked to a company in your PSA have
    theirs sent, each once. Pick a list with `state`; without it, you get
    them all. A failed one shows your PSA's reason, or the mapping's, in
    `reason`: fix it, then Retry PSA Push. Failed pushes are also in the
    daily email to your account's contact.

    Args:
        state (ListPsaPushesState | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPsaPushesResponse200]
     """


    kwargs = _get_kwargs(
        state=state,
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
    state: ListPsaPushesState | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListPsaPushesResponse200 | None:
    """ List PSA Pushes

     >**Required Scope(s):** integrations:read

    The charges, invoices and credit notes sent to your PSA, newest first, each with
    what became of it. Only end users linked to a company in your PSA have
    theirs sent, each once. Pick a list with `state`; without it, you get
    them all. A failed one shows your PSA's reason, or the mapping's, in
    `reason`: fix it, then Retry PSA Push. Failed pushes are also in the
    daily email to your account's contact.

    Args:
        state (ListPsaPushesState | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPsaPushesResponse200
     """


    return sync_detailed(
        client=client,
state=state,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    state: ListPsaPushesState | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListPsaPushesResponse200]:
    """ List PSA Pushes

     >**Required Scope(s):** integrations:read

    The charges, invoices and credit notes sent to your PSA, newest first, each with
    what became of it. Only end users linked to a company in your PSA have
    theirs sent, each once. Pick a list with `state`; without it, you get
    them all. A failed one shows your PSA's reason, or the mapping's, in
    `reason`: fix it, then Retry PSA Push. Failed pushes are also in the
    daily email to your account's contact.

    Args:
        state (ListPsaPushesState | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPsaPushesResponse200]
     """


    kwargs = _get_kwargs(
        state=state,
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
    state: ListPsaPushesState | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListPsaPushesResponse200 | None:
    """ List PSA Pushes

     >**Required Scope(s):** integrations:read

    The charges, invoices and credit notes sent to your PSA, newest first, each with
    what became of it. Only end users linked to a company in your PSA have
    theirs sent, each once. Pick a list with `state`; without it, you get
    them all. A failed one shows your PSA's reason, or the mapping's, in
    `reason`: fix it, then Retry PSA Push. Failed pushes are also in the
    daily email to your account's contact.

    Args:
        state (ListPsaPushesState | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPsaPushesResponse200
     """


    return (await asyncio_detailed(
        client=client,
state=state,
page=page,
per_page=per_page,

    )).parsed
