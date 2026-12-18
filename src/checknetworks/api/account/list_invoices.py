from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_invoices_format import check_list_invoices_format
from ...models.list_invoices_format import ListInvoicesFormat
from ...models.list_invoices_response_200 import ListInvoicesResponse200
from ...models.list_invoices_sort import check_list_invoices_sort
from ...models.list_invoices_sort import ListInvoicesSort
from ...models.list_invoices_status_item import check_list_invoices_status_item
from ...models.list_invoices_status_item import ListInvoicesStatusItem
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    format_: ListInvoicesFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    status: list[ListInvoicesStatusItem] | Unset = UNSET,
    sort: ListInvoicesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    number: str | Unset = UNSET,
    issued_from: datetime.date | Unset = UNSET,
    issued_to: datetime.date | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_

    params["format"] = json_format_

    params["page"] = page

    params["perPage"] = per_page

    json_status: list[str] | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = []
        for status_item_data in status:
            status_item: str = status_item_data
            json_status.append(status_item)


    params["status"] = json_status

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["q"] = q

    params["updatedSince"] = updated_since

    params["createdFrom"] = created_from

    params["createdTo"] = created_to

    params["number"] = number

    json_issued_from: str | Unset = UNSET
    if not isinstance(issued_from, Unset):
        json_issued_from = issued_from.isoformat()
    params["issuedFrom"] = json_issued_from

    json_issued_to: str | Unset = UNSET
    if not isinstance(issued_to, Unset):
        json_issued_to = issued_to.isoformat()
    params["issuedTo"] = json_issued_to


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/invoices",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListInvoicesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListInvoicesResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListInvoicesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    format_: ListInvoicesFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    status: list[ListInvoicesStatusItem] | Unset = UNSET,
    sort: ListInvoicesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    number: str | Unset = UNSET,
    issued_from: datetime.date | Unset = UNSET,
    issued_to: datetime.date | Unset = UNSET,

) -> Response[Error | ListInvoicesResponse200]:
    """ List Invoices

     >**Required Scope(s):** billing:read

    Returns a paginated list of invoices for your account, ordered newest first.
    `q` searches the invoice number.

    ### Bulk export

    For a bulk pull, set `format=csv` or `format=ndjson`. You get the **entire**
    matching result set as one download instead of paged JSON. The `status`,
    `number` and date filters still apply. `page` and `perPage` are ignored.
    `csv` returns `text/csv`, with a header row and one row per invoice.
    `ndjson` returns `application/x-ndjson`, with one JSON object per line,
    each identical to a `results[]` item. An unrecognised `format` returns
    `422`.

    Args:
        format_ (ListInvoicesFormat | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        status (list[ListInvoicesStatusItem] | Unset):
        sort (ListInvoicesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        number (str | Unset):  Example: 000123.
        issued_from (datetime.date | Unset):
        issued_to (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListInvoicesResponse200]
     """


    kwargs = _get_kwargs(
        format_=format_,
page=page,
per_page=per_page,
status=status,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
number=number,
issued_from=issued_from,
issued_to=issued_to,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    format_: ListInvoicesFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    status: list[ListInvoicesStatusItem] | Unset = UNSET,
    sort: ListInvoicesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    number: str | Unset = UNSET,
    issued_from: datetime.date | Unset = UNSET,
    issued_to: datetime.date | Unset = UNSET,

) -> Error | ListInvoicesResponse200 | None:
    """ List Invoices

     >**Required Scope(s):** billing:read

    Returns a paginated list of invoices for your account, ordered newest first.
    `q` searches the invoice number.

    ### Bulk export

    For a bulk pull, set `format=csv` or `format=ndjson`. You get the **entire**
    matching result set as one download instead of paged JSON. The `status`,
    `number` and date filters still apply. `page` and `perPage` are ignored.
    `csv` returns `text/csv`, with a header row and one row per invoice.
    `ndjson` returns `application/x-ndjson`, with one JSON object per line,
    each identical to a `results[]` item. An unrecognised `format` returns
    `422`.

    Args:
        format_ (ListInvoicesFormat | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        status (list[ListInvoicesStatusItem] | Unset):
        sort (ListInvoicesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        number (str | Unset):  Example: 000123.
        issued_from (datetime.date | Unset):
        issued_to (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListInvoicesResponse200
     """


    return sync_detailed(
        client=client,
format_=format_,
page=page,
per_page=per_page,
status=status,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
number=number,
issued_from=issued_from,
issued_to=issued_to,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    format_: ListInvoicesFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    status: list[ListInvoicesStatusItem] | Unset = UNSET,
    sort: ListInvoicesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    number: str | Unset = UNSET,
    issued_from: datetime.date | Unset = UNSET,
    issued_to: datetime.date | Unset = UNSET,

) -> Response[Error | ListInvoicesResponse200]:
    """ List Invoices

     >**Required Scope(s):** billing:read

    Returns a paginated list of invoices for your account, ordered newest first.
    `q` searches the invoice number.

    ### Bulk export

    For a bulk pull, set `format=csv` or `format=ndjson`. You get the **entire**
    matching result set as one download instead of paged JSON. The `status`,
    `number` and date filters still apply. `page` and `perPage` are ignored.
    `csv` returns `text/csv`, with a header row and one row per invoice.
    `ndjson` returns `application/x-ndjson`, with one JSON object per line,
    each identical to a `results[]` item. An unrecognised `format` returns
    `422`.

    Args:
        format_ (ListInvoicesFormat | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        status (list[ListInvoicesStatusItem] | Unset):
        sort (ListInvoicesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        number (str | Unset):  Example: 000123.
        issued_from (datetime.date | Unset):
        issued_to (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListInvoicesResponse200]
     """


    kwargs = _get_kwargs(
        format_=format_,
page=page,
per_page=per_page,
status=status,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
number=number,
issued_from=issued_from,
issued_to=issued_to,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    format_: ListInvoicesFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    status: list[ListInvoicesStatusItem] | Unset = UNSET,
    sort: ListInvoicesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    number: str | Unset = UNSET,
    issued_from: datetime.date | Unset = UNSET,
    issued_to: datetime.date | Unset = UNSET,

) -> Error | ListInvoicesResponse200 | None:
    """ List Invoices

     >**Required Scope(s):** billing:read

    Returns a paginated list of invoices for your account, ordered newest first.
    `q` searches the invoice number.

    ### Bulk export

    For a bulk pull, set `format=csv` or `format=ndjson`. You get the **entire**
    matching result set as one download instead of paged JSON. The `status`,
    `number` and date filters still apply. `page` and `perPage` are ignored.
    `csv` returns `text/csv`, with a header row and one row per invoice.
    `ndjson` returns `application/x-ndjson`, with one JSON object per line,
    each identical to a `results[]` item. An unrecognised `format` returns
    `422`.

    Args:
        format_ (ListInvoicesFormat | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        status (list[ListInvoicesStatusItem] | Unset):
        sort (ListInvoicesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        number (str | Unset):  Example: 000123.
        issued_from (datetime.date | Unset):
        issued_to (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListInvoicesResponse200
     """


    return (await asyncio_detailed(
        client=client,
format_=format_,
page=page,
per_page=per_page,
status=status,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
number=number,
issued_from=issued_from,
issued_to=issued_to,

    )).parsed
