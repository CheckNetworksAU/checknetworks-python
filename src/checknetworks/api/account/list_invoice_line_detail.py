from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_invoice_line_detail_response_200 import ListInvoiceLineDetailResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    invoice_id: str,
    line_id: UUID,
    *,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["page"] = page

    params["perPage"] = per_page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/invoices/{invoice_id}/lines/{line_id}/detail".format(invoice_id=quote(str(invoice_id), safe=""),line_id=quote(str(line_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListInvoiceLineDetailResponse200 | None:
    if response.status_code == 200:
        response_200 = ListInvoiceLineDetailResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListInvoiceLineDetailResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    invoice_id: str,
    line_id: UUID,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListInvoiceLineDetailResponse200]:
    """ List Invoice Line Detail

     >**Required Scope(s):** billing:read

    Returns every row behind one invoice line, a page at a time. The rows are
    the calls a usage line charges, or a transit burst settlement. The invoice
    itself carries the first 50 in each line's `detail`. A line with more gives
    this route as its `detailHref`.

    Args:
        invoice_id (str):
        line_id (UUID):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListInvoiceLineDetailResponse200]
     """


    kwargs = _get_kwargs(
        invoice_id=invoice_id,
line_id=line_id,
page=page,
per_page=per_page,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    invoice_id: str,
    line_id: UUID,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListInvoiceLineDetailResponse200 | None:
    """ List Invoice Line Detail

     >**Required Scope(s):** billing:read

    Returns every row behind one invoice line, a page at a time. The rows are
    the calls a usage line charges, or a transit burst settlement. The invoice
    itself carries the first 50 in each line's `detail`. A line with more gives
    this route as its `detailHref`.

    Args:
        invoice_id (str):
        line_id (UUID):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListInvoiceLineDetailResponse200
     """


    return sync_detailed(
        invoice_id=invoice_id,
line_id=line_id,
client=client,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    invoice_id: str,
    line_id: UUID,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListInvoiceLineDetailResponse200]:
    """ List Invoice Line Detail

     >**Required Scope(s):** billing:read

    Returns every row behind one invoice line, a page at a time. The rows are
    the calls a usage line charges, or a transit burst settlement. The invoice
    itself carries the first 50 in each line's `detail`. A line with more gives
    this route as its `detailHref`.

    Args:
        invoice_id (str):
        line_id (UUID):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListInvoiceLineDetailResponse200]
     """


    kwargs = _get_kwargs(
        invoice_id=invoice_id,
line_id=line_id,
page=page,
per_page=per_page,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    invoice_id: str,
    line_id: UUID,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListInvoiceLineDetailResponse200 | None:
    """ List Invoice Line Detail

     >**Required Scope(s):** billing:read

    Returns every row behind one invoice line, a page at a time. The rows are
    the calls a usage line charges, or a transit burst settlement. The invoice
    itself carries the first 50 in each line's `detail`. A line with more gives
    this route as its `detailHref`.

    Args:
        invoice_id (str):
        line_id (UUID):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListInvoiceLineDetailResponse200
     """


    return (await asyncio_detailed(
        invoice_id=invoice_id,
line_id=line_id,
client=client,
page=page,
per_page=per_page,

    )).parsed
