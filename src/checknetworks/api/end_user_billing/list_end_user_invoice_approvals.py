from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_end_user_invoice_approvals_response_200 import ListEndUserInvoiceApprovalsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["page"] = page

    params["perPage"] = per_page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/end-users/invoice-approvals",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListEndUserInvoiceApprovalsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListEndUserInvoiceApprovalsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListEndUserInvoiceApprovalsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,

) -> Response[Error | ListEndUserInvoiceApprovalsResponse200]:
    """ List Held End-User Invoices

     >**Required Scope(s):** retail:read

    Lists the invoices the bill run held instead of sending, oldest first.
    Each one is held because something on it had no price. While an invoice
    is held, we post nothing to the end user's account and email nothing.
    Release it as it stands, or price what is listed in `unpriced` and rerun
    it.

    Args:
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListEndUserInvoiceApprovalsResponse200]
     """


    kwargs = _get_kwargs(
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
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,

) -> Error | ListEndUserInvoiceApprovalsResponse200 | None:
    """ List Held End-User Invoices

     >**Required Scope(s):** retail:read

    Lists the invoices the bill run held instead of sending, oldest first.
    Each one is held because something on it had no price. While an invoice
    is held, we post nothing to the end user's account and email nothing.
    Release it as it stands, or price what is listed in `unpriced` and rerun
    it.

    Args:
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListEndUserInvoiceApprovalsResponse200
     """


    return sync_detailed(
        client=client,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,

) -> Response[Error | ListEndUserInvoiceApprovalsResponse200]:
    """ List Held End-User Invoices

     >**Required Scope(s):** retail:read

    Lists the invoices the bill run held instead of sending, oldest first.
    Each one is held because something on it had no price. While an invoice
    is held, we post nothing to the end user's account and email nothing.
    Release it as it stands, or price what is listed in `unpriced` and rerun
    it.

    Args:
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListEndUserInvoiceApprovalsResponse200]
     """


    kwargs = _get_kwargs(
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
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,

) -> Error | ListEndUserInvoiceApprovalsResponse200 | None:
    """ List Held End-User Invoices

     >**Required Scope(s):** retail:read

    Lists the invoices the bill run held instead of sending, oldest first.
    Each one is held because something on it had no price. While an invoice
    is held, we post nothing to the end user's account and email nothing.
    Release it as it stands, or price what is listed in `unpriced` and rerun
    it.

    Args:
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListEndUserInvoiceApprovalsResponse200
     """


    return (await asyncio_detailed(
        client=client,
page=page,
per_page=per_page,

    )).parsed
