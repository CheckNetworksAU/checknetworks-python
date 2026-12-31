from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_trunks_format import check_list_trunks_format
from ...models.list_trunks_format import ListTrunksFormat
from ...models.list_trunks_response_200 import ListTrunksResponse200
from ...models.list_trunks_sort import check_list_trunks_sort
from ...models.list_trunks_sort import ListTrunksSort
from ...models.list_trunks_status import check_list_trunks_status
from ...models.list_trunks_status import ListTrunksStatus
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    status: ListTrunksStatus | Unset = UNSET,
    format_: ListTrunksFormat | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListTrunksSort | Unset = UNSET,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_

    params["format"] = json_format_

    params["endUser"] = end_user

    params["page"] = page

    params["perPage"] = per_page

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["q"] = q

    params["externalRef"] = external_ref

    params["updatedSince"] = updated_since

    params["createdFrom"] = created_from

    params["createdTo"] = created_to

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/trunks",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListTrunksResponse200 | None:
    if response.status_code == 200:
        response_200 = ListTrunksResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListTrunksResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: ListTrunksStatus | Unset = UNSET,
    format_: ListTrunksFormat | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListTrunksSort | Unset = UNSET,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | ListTrunksResponse200]:
    """ List SIP Trunks

     >**Required Scope(s):** voice:read

    Returns a paginated list of all SIP trunks assigned to your account, oldest first.
    `q` searches the name, handle, description and SIP username. Filter by
    `endUser` for one end user's trunks and by `status`, as the portal's trunk
    list does. A trunk's `connection.allowList` is on `GET /trunks/{username}`
    only, not here.

    For bulk pulls, set `format=csv` or `format=ndjson`. The response streams
    **every** matching trunk as a single download instead of paged JSON, and
    `page` and `perPage` are ignored. `csv` returns `text/csv`. It has a header
    row, then one row per trunk, with arrays and objects as JSON in their
    cells. `ndjson` returns `application/x-ndjson`. It has one JSON object per
    line, each identical to a `results[]` item. An unrecognised `format`
    returns `422`.

    Args:
        status (ListTrunksStatus | Unset):
        format_ (ListTrunksFormat | Unset):
        end_user (str | Unset):  Example: 100042.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (ListTrunksSort | Unset):
        q (str | Unset):
        external_ref (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListTrunksResponse200]
     """


    kwargs = _get_kwargs(
        status=status,
format_=format_,
end_user=end_user,
page=page,
per_page=per_page,
sort=sort,
q=q,
external_ref=external_ref,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    status: ListTrunksStatus | Unset = UNSET,
    format_: ListTrunksFormat | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListTrunksSort | Unset = UNSET,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | ListTrunksResponse200 | None:
    """ List SIP Trunks

     >**Required Scope(s):** voice:read

    Returns a paginated list of all SIP trunks assigned to your account, oldest first.
    `q` searches the name, handle, description and SIP username. Filter by
    `endUser` for one end user's trunks and by `status`, as the portal's trunk
    list does. A trunk's `connection.allowList` is on `GET /trunks/{username}`
    only, not here.

    For bulk pulls, set `format=csv` or `format=ndjson`. The response streams
    **every** matching trunk as a single download instead of paged JSON, and
    `page` and `perPage` are ignored. `csv` returns `text/csv`. It has a header
    row, then one row per trunk, with arrays and objects as JSON in their
    cells. `ndjson` returns `application/x-ndjson`. It has one JSON object per
    line, each identical to a `results[]` item. An unrecognised `format`
    returns `422`.

    Args:
        status (ListTrunksStatus | Unset):
        format_ (ListTrunksFormat | Unset):
        end_user (str | Unset):  Example: 100042.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (ListTrunksSort | Unset):
        q (str | Unset):
        external_ref (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListTrunksResponse200
     """


    return sync_detailed(
        client=client,
status=status,
format_=format_,
end_user=end_user,
page=page,
per_page=per_page,
sort=sort,
q=q,
external_ref=external_ref,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: ListTrunksStatus | Unset = UNSET,
    format_: ListTrunksFormat | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListTrunksSort | Unset = UNSET,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | ListTrunksResponse200]:
    """ List SIP Trunks

     >**Required Scope(s):** voice:read

    Returns a paginated list of all SIP trunks assigned to your account, oldest first.
    `q` searches the name, handle, description and SIP username. Filter by
    `endUser` for one end user's trunks and by `status`, as the portal's trunk
    list does. A trunk's `connection.allowList` is on `GET /trunks/{username}`
    only, not here.

    For bulk pulls, set `format=csv` or `format=ndjson`. The response streams
    **every** matching trunk as a single download instead of paged JSON, and
    `page` and `perPage` are ignored. `csv` returns `text/csv`. It has a header
    row, then one row per trunk, with arrays and objects as JSON in their
    cells. `ndjson` returns `application/x-ndjson`. It has one JSON object per
    line, each identical to a `results[]` item. An unrecognised `format`
    returns `422`.

    Args:
        status (ListTrunksStatus | Unset):
        format_ (ListTrunksFormat | Unset):
        end_user (str | Unset):  Example: 100042.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (ListTrunksSort | Unset):
        q (str | Unset):
        external_ref (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListTrunksResponse200]
     """


    kwargs = _get_kwargs(
        status=status,
format_=format_,
end_user=end_user,
page=page,
per_page=per_page,
sort=sort,
q=q,
external_ref=external_ref,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    status: ListTrunksStatus | Unset = UNSET,
    format_: ListTrunksFormat | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListTrunksSort | Unset = UNSET,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | ListTrunksResponse200 | None:
    """ List SIP Trunks

     >**Required Scope(s):** voice:read

    Returns a paginated list of all SIP trunks assigned to your account, oldest first.
    `q` searches the name, handle, description and SIP username. Filter by
    `endUser` for one end user's trunks and by `status`, as the portal's trunk
    list does. A trunk's `connection.allowList` is on `GET /trunks/{username}`
    only, not here.

    For bulk pulls, set `format=csv` or `format=ndjson`. The response streams
    **every** matching trunk as a single download instead of paged JSON, and
    `page` and `perPage` are ignored. `csv` returns `text/csv`. It has a header
    row, then one row per trunk, with arrays and objects as JSON in their
    cells. `ndjson` returns `application/x-ndjson`. It has one JSON object per
    line, each identical to a `results[]` item. An unrecognised `format`
    returns `422`.

    Args:
        status (ListTrunksStatus | Unset):
        format_ (ListTrunksFormat | Unset):
        end_user (str | Unset):  Example: 100042.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (ListTrunksSort | Unset):
        q (str | Unset):
        external_ref (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListTrunksResponse200
     """


    return (await asyncio_detailed(
        client=client,
status=status,
format_=format_,
end_user=end_user,
page=page,
per_page=per_page,
sort=sort,
q=q,
external_ref=external_ref,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )).parsed
