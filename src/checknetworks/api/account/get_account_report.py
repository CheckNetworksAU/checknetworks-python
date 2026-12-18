from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_account_report_format import check_get_account_report_format
from ...models.get_account_report_format import GetAccountReportFormat
from ...models.get_account_report_response_200 import GetAccountReportResponse200
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    key: str,
    *,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    as_at: datetime.date | Unset = UNSET,
    format_: GetAccountReportFormat | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    json_as_at: str | Unset = UNSET
    if not isinstance(as_at, Unset):
        json_as_at = as_at.isoformat()
    params["asAt"] = json_as_at

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_

    params["format"] = json_format_


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/reports/{key}".format(key=quote(str(key), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetAccountReportResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAccountReportResponse200.from_dict(response.json())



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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetAccountReportResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    key: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    as_at: datetime.date | Unset = UNSET,
    format_: GetAccountReportFormat | Unset = UNSET,

) -> Response[Error | GetAccountReportResponse200]:
    """ Get Report

     >**Required Scope(s):** billing:read

    Runs one business report for your account. It is the same document the
    Reports page downloads, as JSON, CSV or PDF. A key that is not on
    [List Reports](#tag/Account/operation/list_account_reports) returns
    `404`. While your PSA bills your end users, `gst_summary` returns `404`
    with the reason "Your PSA bills your end users, so it holds your GST
    records. We don't provide the GST summary while it does."

    In JSON the report is a table. `columns` are its headings. Each of
    `rows` is one row of cells, formatted as the download shows them, with
    dollars as decimal strings such as `"1234.50"`. `moneyColumns` lists
    the indexes of the dollar columns. `kpis` are the headline figures.
    `sections` are any small tables shown ahead of the main one.

    Only a report that `takesPeriod` reads `from` and `to`. Without them it
    runs from the first of this month to today. They are calendar dates in
    your account's time zone, whatever `CN-Time-Zone` says. The zone is
    Brisbane until you set one. A day runs from midnight to midnight there,
    so the end-user bill run at 04:00 on the 1st is in that month. `from` and
    `to` come back as the dates you asked for.

    Only `aged_receivables` reads `asAt`. The report is as at the end of that
    day in your account's time zone. It leaves out invoices, payments and
    credits dated after it. Without `asAt` the report is as at now.

    `estimateRows` lists the indexes into `rows` of the rows that are an
    estimate, not invoiced figures. In the margin report they are the "Usage
    so far (not yet billed)" rows and the "Total with usage so far" row, which
    adds them. It is empty when no row is an estimate.

    Args:
        key (str):  Example: usage.
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        as_at (datetime.date | Unset):
        format_ (GetAccountReportFormat | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountReportResponse200]
     """


    kwargs = _get_kwargs(
        key=key,
from_=from_,
to=to,
as_at=as_at,
format_=format_,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    key: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    as_at: datetime.date | Unset = UNSET,
    format_: GetAccountReportFormat | Unset = UNSET,

) -> Error | GetAccountReportResponse200 | None:
    """ Get Report

     >**Required Scope(s):** billing:read

    Runs one business report for your account. It is the same document the
    Reports page downloads, as JSON, CSV or PDF. A key that is not on
    [List Reports](#tag/Account/operation/list_account_reports) returns
    `404`. While your PSA bills your end users, `gst_summary` returns `404`
    with the reason "Your PSA bills your end users, so it holds your GST
    records. We don't provide the GST summary while it does."

    In JSON the report is a table. `columns` are its headings. Each of
    `rows` is one row of cells, formatted as the download shows them, with
    dollars as decimal strings such as `"1234.50"`. `moneyColumns` lists
    the indexes of the dollar columns. `kpis` are the headline figures.
    `sections` are any small tables shown ahead of the main one.

    Only a report that `takesPeriod` reads `from` and `to`. Without them it
    runs from the first of this month to today. They are calendar dates in
    your account's time zone, whatever `CN-Time-Zone` says. The zone is
    Brisbane until you set one. A day runs from midnight to midnight there,
    so the end-user bill run at 04:00 on the 1st is in that month. `from` and
    `to` come back as the dates you asked for.

    Only `aged_receivables` reads `asAt`. The report is as at the end of that
    day in your account's time zone. It leaves out invoices, payments and
    credits dated after it. Without `asAt` the report is as at now.

    `estimateRows` lists the indexes into `rows` of the rows that are an
    estimate, not invoiced figures. In the margin report they are the "Usage
    so far (not yet billed)" rows and the "Total with usage so far" row, which
    adds them. It is empty when no row is an estimate.

    Args:
        key (str):  Example: usage.
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        as_at (datetime.date | Unset):
        format_ (GetAccountReportFormat | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountReportResponse200
     """


    return sync_detailed(
        key=key,
client=client,
from_=from_,
to=to,
as_at=as_at,
format_=format_,

    ).parsed

async def asyncio_detailed(
    key: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    as_at: datetime.date | Unset = UNSET,
    format_: GetAccountReportFormat | Unset = UNSET,

) -> Response[Error | GetAccountReportResponse200]:
    """ Get Report

     >**Required Scope(s):** billing:read

    Runs one business report for your account. It is the same document the
    Reports page downloads, as JSON, CSV or PDF. A key that is not on
    [List Reports](#tag/Account/operation/list_account_reports) returns
    `404`. While your PSA bills your end users, `gst_summary` returns `404`
    with the reason "Your PSA bills your end users, so it holds your GST
    records. We don't provide the GST summary while it does."

    In JSON the report is a table. `columns` are its headings. Each of
    `rows` is one row of cells, formatted as the download shows them, with
    dollars as decimal strings such as `"1234.50"`. `moneyColumns` lists
    the indexes of the dollar columns. `kpis` are the headline figures.
    `sections` are any small tables shown ahead of the main one.

    Only a report that `takesPeriod` reads `from` and `to`. Without them it
    runs from the first of this month to today. They are calendar dates in
    your account's time zone, whatever `CN-Time-Zone` says. The zone is
    Brisbane until you set one. A day runs from midnight to midnight there,
    so the end-user bill run at 04:00 on the 1st is in that month. `from` and
    `to` come back as the dates you asked for.

    Only `aged_receivables` reads `asAt`. The report is as at the end of that
    day in your account's time zone. It leaves out invoices, payments and
    credits dated after it. Without `asAt` the report is as at now.

    `estimateRows` lists the indexes into `rows` of the rows that are an
    estimate, not invoiced figures. In the margin report they are the "Usage
    so far (not yet billed)" rows and the "Total with usage so far" row, which
    adds them. It is empty when no row is an estimate.

    Args:
        key (str):  Example: usage.
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        as_at (datetime.date | Unset):
        format_ (GetAccountReportFormat | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountReportResponse200]
     """


    kwargs = _get_kwargs(
        key=key,
from_=from_,
to=to,
as_at=as_at,
format_=format_,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    key: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    as_at: datetime.date | Unset = UNSET,
    format_: GetAccountReportFormat | Unset = UNSET,

) -> Error | GetAccountReportResponse200 | None:
    """ Get Report

     >**Required Scope(s):** billing:read

    Runs one business report for your account. It is the same document the
    Reports page downloads, as JSON, CSV or PDF. A key that is not on
    [List Reports](#tag/Account/operation/list_account_reports) returns
    `404`. While your PSA bills your end users, `gst_summary` returns `404`
    with the reason "Your PSA bills your end users, so it holds your GST
    records. We don't provide the GST summary while it does."

    In JSON the report is a table. `columns` are its headings. Each of
    `rows` is one row of cells, formatted as the download shows them, with
    dollars as decimal strings such as `"1234.50"`. `moneyColumns` lists
    the indexes of the dollar columns. `kpis` are the headline figures.
    `sections` are any small tables shown ahead of the main one.

    Only a report that `takesPeriod` reads `from` and `to`. Without them it
    runs from the first of this month to today. They are calendar dates in
    your account's time zone, whatever `CN-Time-Zone` says. The zone is
    Brisbane until you set one. A day runs from midnight to midnight there,
    so the end-user bill run at 04:00 on the 1st is in that month. `from` and
    `to` come back as the dates you asked for.

    Only `aged_receivables` reads `asAt`. The report is as at the end of that
    day in your account's time zone. It leaves out invoices, payments and
    credits dated after it. Without `asAt` the report is as at now.

    `estimateRows` lists the indexes into `rows` of the rows that are an
    estimate, not invoiced figures. In the margin report they are the "Usage
    so far (not yet billed)" rows and the "Total with usage so far" row, which
    adds them. It is empty when no row is an estimate.

    Args:
        key (str):  Example: usage.
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        as_at (datetime.date | Unset):
        format_ (GetAccountReportFormat | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountReportResponse200
     """


    return (await asyncio_detailed(
        key=key,
client=client,
from_=from_,
to=to,
as_at=as_at,
format_=format_,

    )).parsed
