from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_account_usage_format import check_get_account_usage_format
from ...models.get_account_usage_format import GetAccountUsageFormat
from ...models.get_account_usage_response_200 import GetAccountUsageResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    month: str | Unset = UNSET,
    format_: GetAccountUsageFormat | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["month"] = month

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_

    params["format"] = json_format_


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/usage",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetAccountUsageResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAccountUsageResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetAccountUsageResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    month: str | Unset = UNSET,
    format_: GetAccountUsageFormat | Unset = UNSET,

) -> Response[Error | GetAccountUsageResponse200]:
    """ Get Usage This Month

     >**Required Scope(s):** billing:read

    Returns what your usage has added to your bill with us for one month so
    far. It covers call charges, data and numbers, grouped as the bill groups
    them, with each group's items. It also gives the month's usage in real
    units. These are the figures the Usage page in the Wholesale Portal shows,
    worked out the way the bill run will charge them. Once the bill is issued,
    find it on [List Invoices](#tag/Account/operation/list_invoices).

    Months run on your bill's calendar. That is your account's time zone, the
    zone your invoices are cut in. You set it in the Wholesale Portal's Company
    Settings, and it is Brisbane until you set another. A month already billed
    stays on the zone its invoice was cut in. You can ask for this month or any
    of the eleven before it. `daysRemaining` is how many days of the month are
    left after today, and `0` for a past month.

    Amounts are dollars as decimal strings. Each comes three ways: without GST,
    its GST, and with GST (`...ExGst`, `...Gst`, `...IncGst`).

    The units count every answered call, including inbound and free ones.
    The charges leave those out.

    The call figures, in the charges and the units, are refreshed every 15
    minutes, so a call can take up to 15 minutes to count here. `asAt` is when
    they were last worked out. Data, SMS and number figures are read as you
    ask. A month already billed still shows its calls here as the month's
    usage; its invoice holds what was charged.

    Set `format=csv` for the Usage page's charges CSV. It has one row per item,
    then each group's subtotal.

    Args:
        month (str | Unset):  Example: 2026-11.
        format_ (GetAccountUsageFormat | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountUsageResponse200]
     """


    kwargs = _get_kwargs(
        month=month,
format_=format_,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    month: str | Unset = UNSET,
    format_: GetAccountUsageFormat | Unset = UNSET,

) -> Error | GetAccountUsageResponse200 | None:
    """ Get Usage This Month

     >**Required Scope(s):** billing:read

    Returns what your usage has added to your bill with us for one month so
    far. It covers call charges, data and numbers, grouped as the bill groups
    them, with each group's items. It also gives the month's usage in real
    units. These are the figures the Usage page in the Wholesale Portal shows,
    worked out the way the bill run will charge them. Once the bill is issued,
    find it on [List Invoices](#tag/Account/operation/list_invoices).

    Months run on your bill's calendar. That is your account's time zone, the
    zone your invoices are cut in. You set it in the Wholesale Portal's Company
    Settings, and it is Brisbane until you set another. A month already billed
    stays on the zone its invoice was cut in. You can ask for this month or any
    of the eleven before it. `daysRemaining` is how many days of the month are
    left after today, and `0` for a past month.

    Amounts are dollars as decimal strings. Each comes three ways: without GST,
    its GST, and with GST (`...ExGst`, `...Gst`, `...IncGst`).

    The units count every answered call, including inbound and free ones.
    The charges leave those out.

    The call figures, in the charges and the units, are refreshed every 15
    minutes, so a call can take up to 15 minutes to count here. `asAt` is when
    they were last worked out. Data, SMS and number figures are read as you
    ask. A month already billed still shows its calls here as the month's
    usage; its invoice holds what was charged.

    Set `format=csv` for the Usage page's charges CSV. It has one row per item,
    then each group's subtotal.

    Args:
        month (str | Unset):  Example: 2026-11.
        format_ (GetAccountUsageFormat | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountUsageResponse200
     """


    return sync_detailed(
        client=client,
month=month,
format_=format_,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    month: str | Unset = UNSET,
    format_: GetAccountUsageFormat | Unset = UNSET,

) -> Response[Error | GetAccountUsageResponse200]:
    """ Get Usage This Month

     >**Required Scope(s):** billing:read

    Returns what your usage has added to your bill with us for one month so
    far. It covers call charges, data and numbers, grouped as the bill groups
    them, with each group's items. It also gives the month's usage in real
    units. These are the figures the Usage page in the Wholesale Portal shows,
    worked out the way the bill run will charge them. Once the bill is issued,
    find it on [List Invoices](#tag/Account/operation/list_invoices).

    Months run on your bill's calendar. That is your account's time zone, the
    zone your invoices are cut in. You set it in the Wholesale Portal's Company
    Settings, and it is Brisbane until you set another. A month already billed
    stays on the zone its invoice was cut in. You can ask for this month or any
    of the eleven before it. `daysRemaining` is how many days of the month are
    left after today, and `0` for a past month.

    Amounts are dollars as decimal strings. Each comes three ways: without GST,
    its GST, and with GST (`...ExGst`, `...Gst`, `...IncGst`).

    The units count every answered call, including inbound and free ones.
    The charges leave those out.

    The call figures, in the charges and the units, are refreshed every 15
    minutes, so a call can take up to 15 minutes to count here. `asAt` is when
    they were last worked out. Data, SMS and number figures are read as you
    ask. A month already billed still shows its calls here as the month's
    usage; its invoice holds what was charged.

    Set `format=csv` for the Usage page's charges CSV. It has one row per item,
    then each group's subtotal.

    Args:
        month (str | Unset):  Example: 2026-11.
        format_ (GetAccountUsageFormat | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountUsageResponse200]
     """


    kwargs = _get_kwargs(
        month=month,
format_=format_,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    month: str | Unset = UNSET,
    format_: GetAccountUsageFormat | Unset = UNSET,

) -> Error | GetAccountUsageResponse200 | None:
    """ Get Usage This Month

     >**Required Scope(s):** billing:read

    Returns what your usage has added to your bill with us for one month so
    far. It covers call charges, data and numbers, grouped as the bill groups
    them, with each group's items. It also gives the month's usage in real
    units. These are the figures the Usage page in the Wholesale Portal shows,
    worked out the way the bill run will charge them. Once the bill is issued,
    find it on [List Invoices](#tag/Account/operation/list_invoices).

    Months run on your bill's calendar. That is your account's time zone, the
    zone your invoices are cut in. You set it in the Wholesale Portal's Company
    Settings, and it is Brisbane until you set another. A month already billed
    stays on the zone its invoice was cut in. You can ask for this month or any
    of the eleven before it. `daysRemaining` is how many days of the month are
    left after today, and `0` for a past month.

    Amounts are dollars as decimal strings. Each comes three ways: without GST,
    its GST, and with GST (`...ExGst`, `...Gst`, `...IncGst`).

    The units count every answered call, including inbound and free ones.
    The charges leave those out.

    The call figures, in the charges and the units, are refreshed every 15
    minutes, so a call can take up to 15 minutes to count here. `asAt` is when
    they were last worked out. Data, SMS and number figures are read as you
    ask. A month already billed still shows its calls here as the month's
    usage; its invoice holds what was charged.

    Set `format=csv` for the Usage page's charges CSV. It has one row per item,
    then each group's subtotal.

    Args:
        month (str | Unset):  Example: 2026-11.
        format_ (GetAccountUsageFormat | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountUsageResponse200
     """


    return (await asyncio_detailed(
        client=client,
month=month,
format_=format_,

    )).parsed
