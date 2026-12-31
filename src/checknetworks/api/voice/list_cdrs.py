from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_cdrs_direction import check_list_cdrs_direction
from ...models.list_cdrs_direction import ListCdrsDirection
from ...models.list_cdrs_disposition import check_list_cdrs_disposition
from ...models.list_cdrs_disposition import ListCdrsDisposition
from ...models.list_cdrs_format import check_list_cdrs_format
from ...models.list_cdrs_format import ListCdrsFormat
from ...models.list_cdrs_period import check_list_cdrs_period
from ...models.list_cdrs_period import ListCdrsPeriod
from ...models.list_cdrs_response_200 import ListCdrsResponse200
from ...models.list_cdrs_sort import check_list_cdrs_sort
from ...models.list_cdrs_sort import ListCdrsSort
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    format_: ListCdrsFormat | Unset = UNSET,
    from_: datetime.date | datetime.datetime | Unset = UNSET,
    cursor: str | Unset = UNSET,
    to: datetime.date | datetime.datetime | Unset = UNSET,
    period: ListCdrsPeriod | Unset = UNSET,
    trunk: str | Unset = UNSET,
    direction: ListCdrsDirection | Unset = UNSET,
    disposition: ListCdrsDisposition | Unset = UNSET,
    invoice: str | Unset = UNSET,
    q: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListCdrsSort | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_

    params["format"] = json_format_

    json_from_: str | Unset
    if isinstance(from_, Unset):
        json_from_ = UNSET
    elif isinstance(from_, datetime.datetime):
        json_from_ = from_.isoformat()
    else:
        json_from_ = from_.isoformat()

    params["from"] = json_from_

    params["cursor"] = cursor

    json_to: str | Unset
    if isinstance(to, Unset):
        json_to = UNSET
    elif isinstance(to, datetime.datetime):
        json_to = to.isoformat()
    else:
        json_to = to.isoformat()

    params["to"] = json_to

    json_period: str | Unset = UNSET
    if not isinstance(period, Unset):
        json_period = period

    params["period"] = json_period

    params["trunk"] = trunk

    json_direction: str | Unset = UNSET
    if not isinstance(direction, Unset):
        json_direction = direction

    params["direction"] = json_direction

    json_disposition: str | Unset = UNSET
    if not isinstance(disposition, Unset):
        json_disposition = disposition

    params["disposition"] = json_disposition

    params["invoice"] = invoice

    params["q"] = q

    params["endUser"] = end_user

    params["page"] = page

    params["perPage"] = per_page

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["updatedSince"] = updated_since

    params["createdFrom"] = created_from

    params["createdTo"] = created_to

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/voice/cdrs",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListCdrsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListCdrsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListCdrsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    format_: ListCdrsFormat | Unset = UNSET,
    from_: datetime.date | datetime.datetime | Unset = UNSET,
    cursor: str | Unset = UNSET,
    to: datetime.date | datetime.datetime | Unset = UNSET,
    period: ListCdrsPeriod | Unset = UNSET,
    trunk: str | Unset = UNSET,
    direction: ListCdrsDirection | Unset = UNSET,
    disposition: ListCdrsDisposition | Unset = UNSET,
    invoice: str | Unset = UNSET,
    q: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListCdrsSort | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | ListCdrsResponse200]:
    """ List Call Detail Records

     >**Required Scope(s):** voice:read

    Returns a paginated list of Call Detail Records (CDRs) for your account.

    Filter by date range with the `from` and `to` query parameters. Send dates in ISO 8601 format, such
    as `2024-01-01T00:00:00Z`. An invalid `from` or `to` returns `422`.

    When you leave out `from`, the window is the **31 days** before `to`. When you leave out `to`, it is
    now. `period=unbilled` starts the window at the start of
    this month instead. You cannot combine it with `from`. `invoice` with no
    `from` has no lower bound, because the invoice bounds the calls. Every
    response gives the window it used in `window`. A cursor keeps the first
    page's window, so a walk does not drift as new calls arrive.

    The list reaches back **13 months**: to the first day of the month 13
    months ago, on the Brisbane calendar. A `from` before that, or an
    `invoice` whose period starts before it, returns `422` on `from`, and so
    do the summary and `format=csv|ndjson`. For older calls, use
    `POST /exports` with `type: cdrs`, which takes any 93-day window however
    old.

    Filter further with `trunk`, `endUser`, `direction`, `disposition`,
    `invoice` and `q`. `GET /voice/cdrs/summary` gives the totals for the same
    filters, and `GET /voice/cdrs/{cgrid}` returns one call. An unknown trunk,
    end user or invoice, or a value outside an enum, is a `422`.

    A page holds at most 200 records. `q` matches the dialled number and the
    caller ID from their start, and the SIP Call-ID whole.

    A re-rated call is listed once, under its `cgrid`, at its new price. It
    has `rerated: true`, and the price before the most recent re-rate is in
    `previousCostExGst`, `previousCostGst` and `previousCostIncGst`. The
    summary counts it once.

    ### Walking a large window

    Page numbers reach at most 10,000 records into the window, which is
    `page × perPage`. A deeper page returns `422`. `total` is exact up to
    10,000. Beyond that it reads 10,000 with `totalIsBounded: true`. To walk
    every record, follow `nextCursor`. Pass it back as `cursor` to get the next
    page, until it is `null`. A cursor page carries `perPage`, `nextCursor` and
    `results` only. Each record is returned exactly once, however many there
    are.

    ### Bulk export

    For bulk pulls, set `format=csv` or `format=ndjson`. The response streams
    the **entire** filtered result set as a single download instead of paged
    JSON. The `from` and `to` window still applies. `page` and `perPage` are
    ignored. `csv` returns `text/csv`, with a header row and one row per call.
    It leaves out the call quality fields, `codec`, `quality` and
    `poorQuality`, which are in the JSON only.
    `ndjson` returns `application/x-ndjson`, with one JSON object per line,
    each identical to a `results[]` item. An unrecognised `format` returns
    `422`. An export covers at most **93 days**. A longer window answers `422`
    on `from`. We audit each export with the API key that made it.

    Args:
        format_ (ListCdrsFormat | Unset):
        from_ (datetime.date | datetime.datetime | Unset):
        cursor (str | Unset):
        to (datetime.date | datetime.datetime | Unset):
        period (ListCdrsPeriod | Unset):
        trunk (str | Unset):
        direction (ListCdrsDirection | Unset):
        disposition (ListCdrsDisposition | Unset):
        invoice (str | Unset):
        q (str | Unset):
        end_user (str | Unset):  Example: 100042.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (ListCdrsSort | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListCdrsResponse200]
     """


    kwargs = _get_kwargs(
        format_=format_,
from_=from_,
cursor=cursor,
to=to,
period=period,
trunk=trunk,
direction=direction,
disposition=disposition,
invoice=invoice,
q=q,
end_user=end_user,
page=page,
per_page=per_page,
sort=sort,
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
    format_: ListCdrsFormat | Unset = UNSET,
    from_: datetime.date | datetime.datetime | Unset = UNSET,
    cursor: str | Unset = UNSET,
    to: datetime.date | datetime.datetime | Unset = UNSET,
    period: ListCdrsPeriod | Unset = UNSET,
    trunk: str | Unset = UNSET,
    direction: ListCdrsDirection | Unset = UNSET,
    disposition: ListCdrsDisposition | Unset = UNSET,
    invoice: str | Unset = UNSET,
    q: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListCdrsSort | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | ListCdrsResponse200 | None:
    """ List Call Detail Records

     >**Required Scope(s):** voice:read

    Returns a paginated list of Call Detail Records (CDRs) for your account.

    Filter by date range with the `from` and `to` query parameters. Send dates in ISO 8601 format, such
    as `2024-01-01T00:00:00Z`. An invalid `from` or `to` returns `422`.

    When you leave out `from`, the window is the **31 days** before `to`. When you leave out `to`, it is
    now. `period=unbilled` starts the window at the start of
    this month instead. You cannot combine it with `from`. `invoice` with no
    `from` has no lower bound, because the invoice bounds the calls. Every
    response gives the window it used in `window`. A cursor keeps the first
    page's window, so a walk does not drift as new calls arrive.

    The list reaches back **13 months**: to the first day of the month 13
    months ago, on the Brisbane calendar. A `from` before that, or an
    `invoice` whose period starts before it, returns `422` on `from`, and so
    do the summary and `format=csv|ndjson`. For older calls, use
    `POST /exports` with `type: cdrs`, which takes any 93-day window however
    old.

    Filter further with `trunk`, `endUser`, `direction`, `disposition`,
    `invoice` and `q`. `GET /voice/cdrs/summary` gives the totals for the same
    filters, and `GET /voice/cdrs/{cgrid}` returns one call. An unknown trunk,
    end user or invoice, or a value outside an enum, is a `422`.

    A page holds at most 200 records. `q` matches the dialled number and the
    caller ID from their start, and the SIP Call-ID whole.

    A re-rated call is listed once, under its `cgrid`, at its new price. It
    has `rerated: true`, and the price before the most recent re-rate is in
    `previousCostExGst`, `previousCostGst` and `previousCostIncGst`. The
    summary counts it once.

    ### Walking a large window

    Page numbers reach at most 10,000 records into the window, which is
    `page × perPage`. A deeper page returns `422`. `total` is exact up to
    10,000. Beyond that it reads 10,000 with `totalIsBounded: true`. To walk
    every record, follow `nextCursor`. Pass it back as `cursor` to get the next
    page, until it is `null`. A cursor page carries `perPage`, `nextCursor` and
    `results` only. Each record is returned exactly once, however many there
    are.

    ### Bulk export

    For bulk pulls, set `format=csv` or `format=ndjson`. The response streams
    the **entire** filtered result set as a single download instead of paged
    JSON. The `from` and `to` window still applies. `page` and `perPage` are
    ignored. `csv` returns `text/csv`, with a header row and one row per call.
    It leaves out the call quality fields, `codec`, `quality` and
    `poorQuality`, which are in the JSON only.
    `ndjson` returns `application/x-ndjson`, with one JSON object per line,
    each identical to a `results[]` item. An unrecognised `format` returns
    `422`. An export covers at most **93 days**. A longer window answers `422`
    on `from`. We audit each export with the API key that made it.

    Args:
        format_ (ListCdrsFormat | Unset):
        from_ (datetime.date | datetime.datetime | Unset):
        cursor (str | Unset):
        to (datetime.date | datetime.datetime | Unset):
        period (ListCdrsPeriod | Unset):
        trunk (str | Unset):
        direction (ListCdrsDirection | Unset):
        disposition (ListCdrsDisposition | Unset):
        invoice (str | Unset):
        q (str | Unset):
        end_user (str | Unset):  Example: 100042.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (ListCdrsSort | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListCdrsResponse200
     """


    return sync_detailed(
        client=client,
format_=format_,
from_=from_,
cursor=cursor,
to=to,
period=period,
trunk=trunk,
direction=direction,
disposition=disposition,
invoice=invoice,
q=q,
end_user=end_user,
page=page,
per_page=per_page,
sort=sort,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    format_: ListCdrsFormat | Unset = UNSET,
    from_: datetime.date | datetime.datetime | Unset = UNSET,
    cursor: str | Unset = UNSET,
    to: datetime.date | datetime.datetime | Unset = UNSET,
    period: ListCdrsPeriod | Unset = UNSET,
    trunk: str | Unset = UNSET,
    direction: ListCdrsDirection | Unset = UNSET,
    disposition: ListCdrsDisposition | Unset = UNSET,
    invoice: str | Unset = UNSET,
    q: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListCdrsSort | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | ListCdrsResponse200]:
    """ List Call Detail Records

     >**Required Scope(s):** voice:read

    Returns a paginated list of Call Detail Records (CDRs) for your account.

    Filter by date range with the `from` and `to` query parameters. Send dates in ISO 8601 format, such
    as `2024-01-01T00:00:00Z`. An invalid `from` or `to` returns `422`.

    When you leave out `from`, the window is the **31 days** before `to`. When you leave out `to`, it is
    now. `period=unbilled` starts the window at the start of
    this month instead. You cannot combine it with `from`. `invoice` with no
    `from` has no lower bound, because the invoice bounds the calls. Every
    response gives the window it used in `window`. A cursor keeps the first
    page's window, so a walk does not drift as new calls arrive.

    The list reaches back **13 months**: to the first day of the month 13
    months ago, on the Brisbane calendar. A `from` before that, or an
    `invoice` whose period starts before it, returns `422` on `from`, and so
    do the summary and `format=csv|ndjson`. For older calls, use
    `POST /exports` with `type: cdrs`, which takes any 93-day window however
    old.

    Filter further with `trunk`, `endUser`, `direction`, `disposition`,
    `invoice` and `q`. `GET /voice/cdrs/summary` gives the totals for the same
    filters, and `GET /voice/cdrs/{cgrid}` returns one call. An unknown trunk,
    end user or invoice, or a value outside an enum, is a `422`.

    A page holds at most 200 records. `q` matches the dialled number and the
    caller ID from their start, and the SIP Call-ID whole.

    A re-rated call is listed once, under its `cgrid`, at its new price. It
    has `rerated: true`, and the price before the most recent re-rate is in
    `previousCostExGst`, `previousCostGst` and `previousCostIncGst`. The
    summary counts it once.

    ### Walking a large window

    Page numbers reach at most 10,000 records into the window, which is
    `page × perPage`. A deeper page returns `422`. `total` is exact up to
    10,000. Beyond that it reads 10,000 with `totalIsBounded: true`. To walk
    every record, follow `nextCursor`. Pass it back as `cursor` to get the next
    page, until it is `null`. A cursor page carries `perPage`, `nextCursor` and
    `results` only. Each record is returned exactly once, however many there
    are.

    ### Bulk export

    For bulk pulls, set `format=csv` or `format=ndjson`. The response streams
    the **entire** filtered result set as a single download instead of paged
    JSON. The `from` and `to` window still applies. `page` and `perPage` are
    ignored. `csv` returns `text/csv`, with a header row and one row per call.
    It leaves out the call quality fields, `codec`, `quality` and
    `poorQuality`, which are in the JSON only.
    `ndjson` returns `application/x-ndjson`, with one JSON object per line,
    each identical to a `results[]` item. An unrecognised `format` returns
    `422`. An export covers at most **93 days**. A longer window answers `422`
    on `from`. We audit each export with the API key that made it.

    Args:
        format_ (ListCdrsFormat | Unset):
        from_ (datetime.date | datetime.datetime | Unset):
        cursor (str | Unset):
        to (datetime.date | datetime.datetime | Unset):
        period (ListCdrsPeriod | Unset):
        trunk (str | Unset):
        direction (ListCdrsDirection | Unset):
        disposition (ListCdrsDisposition | Unset):
        invoice (str | Unset):
        q (str | Unset):
        end_user (str | Unset):  Example: 100042.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (ListCdrsSort | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListCdrsResponse200]
     """


    kwargs = _get_kwargs(
        format_=format_,
from_=from_,
cursor=cursor,
to=to,
period=period,
trunk=trunk,
direction=direction,
disposition=disposition,
invoice=invoice,
q=q,
end_user=end_user,
page=page,
per_page=per_page,
sort=sort,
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
    format_: ListCdrsFormat | Unset = UNSET,
    from_: datetime.date | datetime.datetime | Unset = UNSET,
    cursor: str | Unset = UNSET,
    to: datetime.date | datetime.datetime | Unset = UNSET,
    period: ListCdrsPeriod | Unset = UNSET,
    trunk: str | Unset = UNSET,
    direction: ListCdrsDirection | Unset = UNSET,
    disposition: ListCdrsDisposition | Unset = UNSET,
    invoice: str | Unset = UNSET,
    q: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListCdrsSort | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | ListCdrsResponse200 | None:
    """ List Call Detail Records

     >**Required Scope(s):** voice:read

    Returns a paginated list of Call Detail Records (CDRs) for your account.

    Filter by date range with the `from` and `to` query parameters. Send dates in ISO 8601 format, such
    as `2024-01-01T00:00:00Z`. An invalid `from` or `to` returns `422`.

    When you leave out `from`, the window is the **31 days** before `to`. When you leave out `to`, it is
    now. `period=unbilled` starts the window at the start of
    this month instead. You cannot combine it with `from`. `invoice` with no
    `from` has no lower bound, because the invoice bounds the calls. Every
    response gives the window it used in `window`. A cursor keeps the first
    page's window, so a walk does not drift as new calls arrive.

    The list reaches back **13 months**: to the first day of the month 13
    months ago, on the Brisbane calendar. A `from` before that, or an
    `invoice` whose period starts before it, returns `422` on `from`, and so
    do the summary and `format=csv|ndjson`. For older calls, use
    `POST /exports` with `type: cdrs`, which takes any 93-day window however
    old.

    Filter further with `trunk`, `endUser`, `direction`, `disposition`,
    `invoice` and `q`. `GET /voice/cdrs/summary` gives the totals for the same
    filters, and `GET /voice/cdrs/{cgrid}` returns one call. An unknown trunk,
    end user or invoice, or a value outside an enum, is a `422`.

    A page holds at most 200 records. `q` matches the dialled number and the
    caller ID from their start, and the SIP Call-ID whole.

    A re-rated call is listed once, under its `cgrid`, at its new price. It
    has `rerated: true`, and the price before the most recent re-rate is in
    `previousCostExGst`, `previousCostGst` and `previousCostIncGst`. The
    summary counts it once.

    ### Walking a large window

    Page numbers reach at most 10,000 records into the window, which is
    `page × perPage`. A deeper page returns `422`. `total` is exact up to
    10,000. Beyond that it reads 10,000 with `totalIsBounded: true`. To walk
    every record, follow `nextCursor`. Pass it back as `cursor` to get the next
    page, until it is `null`. A cursor page carries `perPage`, `nextCursor` and
    `results` only. Each record is returned exactly once, however many there
    are.

    ### Bulk export

    For bulk pulls, set `format=csv` or `format=ndjson`. The response streams
    the **entire** filtered result set as a single download instead of paged
    JSON. The `from` and `to` window still applies. `page` and `perPage` are
    ignored. `csv` returns `text/csv`, with a header row and one row per call.
    It leaves out the call quality fields, `codec`, `quality` and
    `poorQuality`, which are in the JSON only.
    `ndjson` returns `application/x-ndjson`, with one JSON object per line,
    each identical to a `results[]` item. An unrecognised `format` returns
    `422`. An export covers at most **93 days**. A longer window answers `422`
    on `from`. We audit each export with the API key that made it.

    Args:
        format_ (ListCdrsFormat | Unset):
        from_ (datetime.date | datetime.datetime | Unset):
        cursor (str | Unset):
        to (datetime.date | datetime.datetime | Unset):
        period (ListCdrsPeriod | Unset):
        trunk (str | Unset):
        direction (ListCdrsDirection | Unset):
        disposition (ListCdrsDisposition | Unset):
        invoice (str | Unset):
        q (str | Unset):
        end_user (str | Unset):  Example: 100042.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (ListCdrsSort | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListCdrsResponse200
     """


    return (await asyncio_detailed(
        client=client,
format_=format_,
from_=from_,
cursor=cursor,
to=to,
period=period,
trunk=trunk,
direction=direction,
disposition=disposition,
invoice=invoice,
q=q,
end_user=end_user,
page=page,
per_page=per_page,
sort=sort,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )).parsed
