from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_faxes_direction import check_list_faxes_direction
from ...models.list_faxes_direction import ListFaxesDirection
from ...models.list_faxes_response_200 import ListFaxesResponse200
from ...models.list_faxes_status import check_list_faxes_status
from ...models.list_faxes_status import ListFaxesStatus
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    direction: ListFaxesDirection | Unset = UNSET,
    number: str | Unset = UNSET,
    q: str | Unset = UNSET,
    status: ListFaxesStatus | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_direction: str | Unset = UNSET
    if not isinstance(direction, Unset):
        json_direction = direction

    params["direction"] = json_direction

    params["number"] = number

    params["q"] = q

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["from"] = from_

    params["to"] = to

    params["cursor"] = cursor

    params["perPage"] = per_page

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/fax/documents",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListFaxesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListFaxesResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListFaxesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    direction: ListFaxesDirection | Unset = UNSET,
    number: str | Unset = UNSET,
    q: str | Unset = UNSET,
    status: ListFaxesStatus | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | ListFaxesResponse200]:
    """ List Faxes

     >**Required Scope(s):** fax:read

    Returns every fax sent and received on your numbers, your end users'
    included, newest first. It is the portal's **Fax History**. You get
    metadata only, never the document.

    A key for one end user gets only that end user's faxes.

    A page carries `perPage`, `nextCursor` and `results`. Pass `nextCursor`
    back as `cursor` for the next page. Stop when it is `null`.

    Args:
        direction (ListFaxesDirection | Unset):
        number (str | Unset):  Example: 61299999999.
        q (str | Unset):
        status (ListFaxesStatus | Unset):
        from_ (str | Unset):  Example: 2026-11-01.
        to (str | Unset):  Example: 2026-11-01.
        cursor (str | Unset):
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListFaxesResponse200]
     """


    kwargs = _get_kwargs(
        direction=direction,
number=number,
q=q,
status=status,
from_=from_,
to=to,
cursor=cursor,
per_page=per_page,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    direction: ListFaxesDirection | Unset = UNSET,
    number: str | Unset = UNSET,
    q: str | Unset = UNSET,
    status: ListFaxesStatus | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | ListFaxesResponse200 | None:
    """ List Faxes

     >**Required Scope(s):** fax:read

    Returns every fax sent and received on your numbers, your end users'
    included, newest first. It is the portal's **Fax History**. You get
    metadata only, never the document.

    A key for one end user gets only that end user's faxes.

    A page carries `perPage`, `nextCursor` and `results`. Pass `nextCursor`
    back as `cursor` for the next page. Stop when it is `null`.

    Args:
        direction (ListFaxesDirection | Unset):
        number (str | Unset):  Example: 61299999999.
        q (str | Unset):
        status (ListFaxesStatus | Unset):
        from_ (str | Unset):  Example: 2026-11-01.
        to (str | Unset):  Example: 2026-11-01.
        cursor (str | Unset):
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListFaxesResponse200
     """


    return sync_detailed(
        client=client,
direction=direction,
number=number,
q=q,
status=status,
from_=from_,
to=to,
cursor=cursor,
per_page=per_page,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    direction: ListFaxesDirection | Unset = UNSET,
    number: str | Unset = UNSET,
    q: str | Unset = UNSET,
    status: ListFaxesStatus | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | ListFaxesResponse200]:
    """ List Faxes

     >**Required Scope(s):** fax:read

    Returns every fax sent and received on your numbers, your end users'
    included, newest first. It is the portal's **Fax History**. You get
    metadata only, never the document.

    A key for one end user gets only that end user's faxes.

    A page carries `perPage`, `nextCursor` and `results`. Pass `nextCursor`
    back as `cursor` for the next page. Stop when it is `null`.

    Args:
        direction (ListFaxesDirection | Unset):
        number (str | Unset):  Example: 61299999999.
        q (str | Unset):
        status (ListFaxesStatus | Unset):
        from_ (str | Unset):  Example: 2026-11-01.
        to (str | Unset):  Example: 2026-11-01.
        cursor (str | Unset):
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListFaxesResponse200]
     """


    kwargs = _get_kwargs(
        direction=direction,
number=number,
q=q,
status=status,
from_=from_,
to=to,
cursor=cursor,
per_page=per_page,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    direction: ListFaxesDirection | Unset = UNSET,
    number: str | Unset = UNSET,
    q: str | Unset = UNSET,
    status: ListFaxesStatus | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | ListFaxesResponse200 | None:
    """ List Faxes

     >**Required Scope(s):** fax:read

    Returns every fax sent and received on your numbers, your end users'
    included, newest first. It is the portal's **Fax History**. You get
    metadata only, never the document.

    A key for one end user gets only that end user's faxes.

    A page carries `perPage`, `nextCursor` and `results`. Pass `nextCursor`
    back as `cursor` for the next page. Stop when it is `null`.

    Args:
        direction (ListFaxesDirection | Unset):
        number (str | Unset):  Example: 61299999999.
        q (str | Unset):
        status (ListFaxesStatus | Unset):
        from_ (str | Unset):  Example: 2026-11-01.
        to (str | Unset):  Example: 2026-11-01.
        cursor (str | Unset):
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListFaxesResponse200
     """


    return (await asyncio_detailed(
        client=client,
direction=direction,
number=number,
q=q,
status=status,
from_=from_,
to=to,
cursor=cursor,
per_page=per_page,
brand=brand,

    )).parsed
