from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_end_user_invoices_format import check_list_end_user_invoices_format
from ...models.list_end_user_invoices_format import ListEndUserInvoicesFormat
from ...models.list_end_user_invoices_response_200 import ListEndUserInvoicesResponse200
from ...models.list_end_user_invoices_status import check_list_end_user_invoices_status
from ...models.list_end_user_invoices_status import ListEndUserInvoicesStatus
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    end_user: str | Unset = UNSET,
    status: ListEndUserInvoicesStatus | Unset = UNSET,
    issued_from: datetime.date | Unset = UNSET,
    issued_to: datetime.date | Unset = UNSET,
    number: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    format_: ListEndUserInvoicesFormat | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["endUser"] = end_user

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_issued_from: str | Unset = UNSET
    if not isinstance(issued_from, Unset):
        json_issued_from = issued_from.isoformat()
    params["issuedFrom"] = json_issued_from

    json_issued_to: str | Unset = UNSET
    if not isinstance(issued_to, Unset):
        json_issued_to = issued_to.isoformat()
    params["issuedTo"] = json_issued_to

    params["number"] = number

    params["page"] = page

    params["perPage"] = per_page

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_

    params["format"] = json_format_

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/end-users/invoices",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListEndUserInvoicesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListEndUserInvoicesResponse200.from_dict(response.json())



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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListEndUserInvoicesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    end_user: str | Unset = UNSET,
    status: ListEndUserInvoicesStatus | Unset = UNSET,
    issued_from: datetime.date | Unset = UNSET,
    issued_to: datetime.date | Unset = UNSET,
    number: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    format_: ListEndUserInvoicesFormat | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | ListEndUserInvoicesResponse200]:
    """ List End-User Invoices

     >**Required Scope(s):** retail:read

    Lists the invoices you issued to your end users, newest first. It
    includes issued, paid and void invoices. An invoice held for approval is
    on
    [/end-users/invoice-approvals](#tag/End-User-Billing/operation/list_end_user_invoice_approvals)
    until it is released. The invoices Check Networks issues to you are on
    `/account/invoices`, and never here.

    A billing period can have two invoices or more: its own, and a bill for
    fees in advance, which has `advanceBill` set.

    It answers 404 unless your account bills its end users.

    `?format=csv` or `?format=ndjson` streams every matching invoice instead
    of a page.

    Args:
        end_user (str | Unset):
        status (ListEndUserInvoicesStatus | Unset):
        issued_from (datetime.date | Unset):
        issued_to (datetime.date | Unset):
        number (str | Unset):
        page (int | Unset):
        per_page (int | Unset):
        format_ (ListEndUserInvoicesFormat | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListEndUserInvoicesResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
status=status,
issued_from=issued_from,
issued_to=issued_to,
number=number,
page=page,
per_page=per_page,
format_=format_,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    end_user: str | Unset = UNSET,
    status: ListEndUserInvoicesStatus | Unset = UNSET,
    issued_from: datetime.date | Unset = UNSET,
    issued_to: datetime.date | Unset = UNSET,
    number: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    format_: ListEndUserInvoicesFormat | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | ListEndUserInvoicesResponse200 | None:
    """ List End-User Invoices

     >**Required Scope(s):** retail:read

    Lists the invoices you issued to your end users, newest first. It
    includes issued, paid and void invoices. An invoice held for approval is
    on
    [/end-users/invoice-approvals](#tag/End-User-Billing/operation/list_end_user_invoice_approvals)
    until it is released. The invoices Check Networks issues to you are on
    `/account/invoices`, and never here.

    A billing period can have two invoices or more: its own, and a bill for
    fees in advance, which has `advanceBill` set.

    It answers 404 unless your account bills its end users.

    `?format=csv` or `?format=ndjson` streams every matching invoice instead
    of a page.

    Args:
        end_user (str | Unset):
        status (ListEndUserInvoicesStatus | Unset):
        issued_from (datetime.date | Unset):
        issued_to (datetime.date | Unset):
        number (str | Unset):
        page (int | Unset):
        per_page (int | Unset):
        format_ (ListEndUserInvoicesFormat | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListEndUserInvoicesResponse200
     """


    return sync_detailed(
        client=client,
end_user=end_user,
status=status,
issued_from=issued_from,
issued_to=issued_to,
number=number,
page=page,
per_page=per_page,
format_=format_,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    end_user: str | Unset = UNSET,
    status: ListEndUserInvoicesStatus | Unset = UNSET,
    issued_from: datetime.date | Unset = UNSET,
    issued_to: datetime.date | Unset = UNSET,
    number: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    format_: ListEndUserInvoicesFormat | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | ListEndUserInvoicesResponse200]:
    """ List End-User Invoices

     >**Required Scope(s):** retail:read

    Lists the invoices you issued to your end users, newest first. It
    includes issued, paid and void invoices. An invoice held for approval is
    on
    [/end-users/invoice-approvals](#tag/End-User-Billing/operation/list_end_user_invoice_approvals)
    until it is released. The invoices Check Networks issues to you are on
    `/account/invoices`, and never here.

    A billing period can have two invoices or more: its own, and a bill for
    fees in advance, which has `advanceBill` set.

    It answers 404 unless your account bills its end users.

    `?format=csv` or `?format=ndjson` streams every matching invoice instead
    of a page.

    Args:
        end_user (str | Unset):
        status (ListEndUserInvoicesStatus | Unset):
        issued_from (datetime.date | Unset):
        issued_to (datetime.date | Unset):
        number (str | Unset):
        page (int | Unset):
        per_page (int | Unset):
        format_ (ListEndUserInvoicesFormat | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListEndUserInvoicesResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
status=status,
issued_from=issued_from,
issued_to=issued_to,
number=number,
page=page,
per_page=per_page,
format_=format_,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    end_user: str | Unset = UNSET,
    status: ListEndUserInvoicesStatus | Unset = UNSET,
    issued_from: datetime.date | Unset = UNSET,
    issued_to: datetime.date | Unset = UNSET,
    number: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    format_: ListEndUserInvoicesFormat | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | ListEndUserInvoicesResponse200 | None:
    """ List End-User Invoices

     >**Required Scope(s):** retail:read

    Lists the invoices you issued to your end users, newest first. It
    includes issued, paid and void invoices. An invoice held for approval is
    on
    [/end-users/invoice-approvals](#tag/End-User-Billing/operation/list_end_user_invoice_approvals)
    until it is released. The invoices Check Networks issues to you are on
    `/account/invoices`, and never here.

    A billing period can have two invoices or more: its own, and a bill for
    fees in advance, which has `advanceBill` set.

    It answers 404 unless your account bills its end users.

    `?format=csv` or `?format=ndjson` streams every matching invoice instead
    of a page.

    Args:
        end_user (str | Unset):
        status (ListEndUserInvoicesStatus | Unset):
        issued_from (datetime.date | Unset):
        issued_to (datetime.date | Unset):
        number (str | Unset):
        page (int | Unset):
        per_page (int | Unset):
        format_ (ListEndUserInvoicesFormat | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListEndUserInvoicesResponse200
     """


    return (await asyncio_detailed(
        client=client,
end_user=end_user,
status=status,
issued_from=issued_from,
issued_to=issued_to,
number=number,
page=page,
per_page=per_page,
format_=format_,
brand=brand,

    )).parsed
