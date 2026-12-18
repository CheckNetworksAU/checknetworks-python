from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_payments_format import check_list_payments_format
from ...models.list_payments_format import ListPaymentsFormat
from ...models.list_payments_response_200 import ListPaymentsResponse200
from ...models.list_payments_sort import check_list_payments_sort
from ...models.list_payments_sort import ListPaymentsSort
from ...models.list_payments_status_item import check_list_payments_status_item
from ...models.list_payments_status_item import ListPaymentsStatusItem
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    format_: ListPaymentsFormat | Unset = UNSET,
    paid_from: datetime.date | Unset = UNSET,
    paid_to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    status: list[ListPaymentsStatusItem] | Unset = UNSET,
    sort: ListPaymentsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_

    params["format"] = json_format_

    json_paid_from: str | Unset = UNSET
    if not isinstance(paid_from, Unset):
        json_paid_from = paid_from.isoformat()
    params["paidFrom"] = json_paid_from

    json_paid_to: str | Unset = UNSET
    if not isinstance(paid_to, Unset):
        json_paid_to = paid_to.isoformat()
    params["paidTo"] = json_paid_to

    params["page"] = page

    params["perPage"] = per_page

    params["cursor"] = cursor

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


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/payments",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListPaymentsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListPaymentsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListPaymentsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    format_: ListPaymentsFormat | Unset = UNSET,
    paid_from: datetime.date | Unset = UNSET,
    paid_to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    status: list[ListPaymentsStatusItem] | Unset = UNSET,
    sort: ListPaymentsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Response[Error | ListPaymentsResponse200]:
    """ List Payments

     >**Required Scope(s):** billing:read

    Returns a paginated list of the payments received on your account, newest
    first. Each payment lists the invoices it settled and how much of each. Use
    it with [List Invoices](#tag/Account/operation/list_invoices) and
    [List Credit Notes](#tag/Account/operation/list_credit_notes) to reconcile
    what you paid against what you were invoiced.

    A payment your bank later dishonours stays in the list with
    `status: reversed`, so you can see the money's return too. Its `invoices`
    are the ones it settled before the reversal.

    To walk every payment while new ones arrive, follow `nextCursor`. Pass it
    back as `cursor` until it is `null`. `q` searches the payment reference.

    ### Bulk export

    For a bulk pull, set `format=csv` or `format=ndjson`. You get the **entire**
    result set as one download instead of paged JSON, and `page` and `perPage`
    are ignored. `csv` returns `text/csv`, with a header row and one row per
    payment. `invoices` is a JSON array in its cell. `ndjson` returns
    `application/x-ndjson`, with one JSON object per line, each identical to a
    `results[]` item. An unrecognised `format` returns `422`.

    Args:
        format_ (ListPaymentsFormat | Unset):
        paid_from (datetime.date | Unset):
        paid_to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        status (list[ListPaymentsStatusItem] | Unset):
        sort (ListPaymentsSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPaymentsResponse200]
     """


    kwargs = _get_kwargs(
        format_=format_,
paid_from=paid_from,
paid_to=paid_to,
page=page,
per_page=per_page,
cursor=cursor,
status=status,
sort=sort,
q=q,
updated_since=updated_since,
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
    format_: ListPaymentsFormat | Unset = UNSET,
    paid_from: datetime.date | Unset = UNSET,
    paid_to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    status: list[ListPaymentsStatusItem] | Unset = UNSET,
    sort: ListPaymentsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Error | ListPaymentsResponse200 | None:
    """ List Payments

     >**Required Scope(s):** billing:read

    Returns a paginated list of the payments received on your account, newest
    first. Each payment lists the invoices it settled and how much of each. Use
    it with [List Invoices](#tag/Account/operation/list_invoices) and
    [List Credit Notes](#tag/Account/operation/list_credit_notes) to reconcile
    what you paid against what you were invoiced.

    A payment your bank later dishonours stays in the list with
    `status: reversed`, so you can see the money's return too. Its `invoices`
    are the ones it settled before the reversal.

    To walk every payment while new ones arrive, follow `nextCursor`. Pass it
    back as `cursor` until it is `null`. `q` searches the payment reference.

    ### Bulk export

    For a bulk pull, set `format=csv` or `format=ndjson`. You get the **entire**
    result set as one download instead of paged JSON, and `page` and `perPage`
    are ignored. `csv` returns `text/csv`, with a header row and one row per
    payment. `invoices` is a JSON array in its cell. `ndjson` returns
    `application/x-ndjson`, with one JSON object per line, each identical to a
    `results[]` item. An unrecognised `format` returns `422`.

    Args:
        format_ (ListPaymentsFormat | Unset):
        paid_from (datetime.date | Unset):
        paid_to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        status (list[ListPaymentsStatusItem] | Unset):
        sort (ListPaymentsSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPaymentsResponse200
     """


    return sync_detailed(
        client=client,
format_=format_,
paid_from=paid_from,
paid_to=paid_to,
page=page,
per_page=per_page,
cursor=cursor,
status=status,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    format_: ListPaymentsFormat | Unset = UNSET,
    paid_from: datetime.date | Unset = UNSET,
    paid_to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    status: list[ListPaymentsStatusItem] | Unset = UNSET,
    sort: ListPaymentsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Response[Error | ListPaymentsResponse200]:
    """ List Payments

     >**Required Scope(s):** billing:read

    Returns a paginated list of the payments received on your account, newest
    first. Each payment lists the invoices it settled and how much of each. Use
    it with [List Invoices](#tag/Account/operation/list_invoices) and
    [List Credit Notes](#tag/Account/operation/list_credit_notes) to reconcile
    what you paid against what you were invoiced.

    A payment your bank later dishonours stays in the list with
    `status: reversed`, so you can see the money's return too. Its `invoices`
    are the ones it settled before the reversal.

    To walk every payment while new ones arrive, follow `nextCursor`. Pass it
    back as `cursor` until it is `null`. `q` searches the payment reference.

    ### Bulk export

    For a bulk pull, set `format=csv` or `format=ndjson`. You get the **entire**
    result set as one download instead of paged JSON, and `page` and `perPage`
    are ignored. `csv` returns `text/csv`, with a header row and one row per
    payment. `invoices` is a JSON array in its cell. `ndjson` returns
    `application/x-ndjson`, with one JSON object per line, each identical to a
    `results[]` item. An unrecognised `format` returns `422`.

    Args:
        format_ (ListPaymentsFormat | Unset):
        paid_from (datetime.date | Unset):
        paid_to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        status (list[ListPaymentsStatusItem] | Unset):
        sort (ListPaymentsSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPaymentsResponse200]
     """


    kwargs = _get_kwargs(
        format_=format_,
paid_from=paid_from,
paid_to=paid_to,
page=page,
per_page=per_page,
cursor=cursor,
status=status,
sort=sort,
q=q,
updated_since=updated_since,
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
    format_: ListPaymentsFormat | Unset = UNSET,
    paid_from: datetime.date | Unset = UNSET,
    paid_to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    status: list[ListPaymentsStatusItem] | Unset = UNSET,
    sort: ListPaymentsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Error | ListPaymentsResponse200 | None:
    """ List Payments

     >**Required Scope(s):** billing:read

    Returns a paginated list of the payments received on your account, newest
    first. Each payment lists the invoices it settled and how much of each. Use
    it with [List Invoices](#tag/Account/operation/list_invoices) and
    [List Credit Notes](#tag/Account/operation/list_credit_notes) to reconcile
    what you paid against what you were invoiced.

    A payment your bank later dishonours stays in the list with
    `status: reversed`, so you can see the money's return too. Its `invoices`
    are the ones it settled before the reversal.

    To walk every payment while new ones arrive, follow `nextCursor`. Pass it
    back as `cursor` until it is `null`. `q` searches the payment reference.

    ### Bulk export

    For a bulk pull, set `format=csv` or `format=ndjson`. You get the **entire**
    result set as one download instead of paged JSON, and `page` and `perPage`
    are ignored. `csv` returns `text/csv`, with a header row and one row per
    payment. `invoices` is a JSON array in its cell. `ndjson` returns
    `application/x-ndjson`, with one JSON object per line, each identical to a
    `results[]` item. An unrecognised `format` returns `422`.

    Args:
        format_ (ListPaymentsFormat | Unset):
        paid_from (datetime.date | Unset):
        paid_to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        status (list[ListPaymentsStatusItem] | Unset):
        sort (ListPaymentsSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPaymentsResponse200
     """


    return (await asyncio_detailed(
        client=client,
format_=format_,
paid_from=paid_from,
paid_to=paid_to,
page=page,
per_page=per_page,
cursor=cursor,
status=status,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,

    )).parsed
