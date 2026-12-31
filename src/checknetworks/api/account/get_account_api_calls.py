from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_account_api_calls_response_200 import GetAccountApiCallsResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    key: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    path: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["from"] = from_

    params["to"] = to

    json_key: str | Unset = UNSET
    if not isinstance(key, Unset):
        json_key = str(key)
    params["key"] = json_key

    params["status"] = status

    params["path"] = path

    params["page"] = page

    params["perPage"] = per_page

    params["cursor"] = cursor

    params["createdFrom"] = created_from

    params["createdTo"] = created_to


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/api-calls",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetAccountApiCallsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAccountApiCallsResponse200.from_dict(response.json())



        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetAccountApiCallsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    key: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    path: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Response[Error | GetAccountApiCallsResponse200]:
    """ List Recent API Calls

     Returns the calls your API keys made in the last 30 days, newest first.
    Use it to debug an integration. It shows which calls failed, how long each
    took, and which addresses used each key. It is the same list as the Recent
    API Calls panel on the API Keys page. A call refused for its key is listed
    too. That covers a revoked key, a missing scope, and an address not on the
    key's allowlist. A call with no valid token belongs to no account, so it is
    not listed. A key without `safety:read` doesn't get calls to the family
    violence safety endpoints.

    Each entry is a summary only. It never holds the request or response body,
    the query string or a header. Page with `page`, or follow `nextCursor` by
    passing it back as `cursor` until it is `null`. A cursor page carries
    `perPage`, `nextCursor` and `results` only.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        key (UUID | Unset):
        status (str | Unset):
        path (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountApiCallsResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
key=key,
status=status,
path=path,
page=page,
per_page=per_page,
cursor=cursor,
created_from=created_from,
created_to=created_to,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    key: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    path: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Error | GetAccountApiCallsResponse200 | None:
    """ List Recent API Calls

     Returns the calls your API keys made in the last 30 days, newest first.
    Use it to debug an integration. It shows which calls failed, how long each
    took, and which addresses used each key. It is the same list as the Recent
    API Calls panel on the API Keys page. A call refused for its key is listed
    too. That covers a revoked key, a missing scope, and an address not on the
    key's allowlist. A call with no valid token belongs to no account, so it is
    not listed. A key without `safety:read` doesn't get calls to the family
    violence safety endpoints.

    Each entry is a summary only. It never holds the request or response body,
    the query string or a header. Page with `page`, or follow `nextCursor` by
    passing it back as `cursor` until it is `null`. A cursor page carries
    `perPage`, `nextCursor` and `results` only.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        key (UUID | Unset):
        status (str | Unset):
        path (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountApiCallsResponse200
     """


    return sync_detailed(
        client=client,
from_=from_,
to=to,
key=key,
status=status,
path=path,
page=page,
per_page=per_page,
cursor=cursor,
created_from=created_from,
created_to=created_to,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    key: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    path: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Response[Error | GetAccountApiCallsResponse200]:
    """ List Recent API Calls

     Returns the calls your API keys made in the last 30 days, newest first.
    Use it to debug an integration. It shows which calls failed, how long each
    took, and which addresses used each key. It is the same list as the Recent
    API Calls panel on the API Keys page. A call refused for its key is listed
    too. That covers a revoked key, a missing scope, and an address not on the
    key's allowlist. A call with no valid token belongs to no account, so it is
    not listed. A key without `safety:read` doesn't get calls to the family
    violence safety endpoints.

    Each entry is a summary only. It never holds the request or response body,
    the query string or a header. Page with `page`, or follow `nextCursor` by
    passing it back as `cursor` until it is `null`. A cursor page carries
    `perPage`, `nextCursor` and `results` only.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        key (UUID | Unset):
        status (str | Unset):
        path (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountApiCallsResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
key=key,
status=status,
path=path,
page=page,
per_page=per_page,
cursor=cursor,
created_from=created_from,
created_to=created_to,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    key: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    path: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Error | GetAccountApiCallsResponse200 | None:
    """ List Recent API Calls

     Returns the calls your API keys made in the last 30 days, newest first.
    Use it to debug an integration. It shows which calls failed, how long each
    took, and which addresses used each key. It is the same list as the Recent
    API Calls panel on the API Keys page. A call refused for its key is listed
    too. That covers a revoked key, a missing scope, and an address not on the
    key's allowlist. A call with no valid token belongs to no account, so it is
    not listed. A key without `safety:read` doesn't get calls to the family
    violence safety endpoints.

    Each entry is a summary only. It never holds the request or response body,
    the query string or a header. Page with `page`, or follow `nextCursor` by
    passing it back as `cursor` until it is `null`. A cursor page carries
    `perPage`, `nextCursor` and `results` only.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        key (UUID | Unset):
        status (str | Unset):
        path (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountApiCallsResponse200
     """


    return (await asyncio_detailed(
        client=client,
from_=from_,
to=to,
key=key,
status=status,
path=path,
page=page,
per_page=per_page,
cursor=cursor,
created_from=created_from,
created_to=created_to,

    )).parsed
