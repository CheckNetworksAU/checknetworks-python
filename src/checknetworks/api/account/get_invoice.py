from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_invoice_format import check_get_invoice_format
from ...models.get_invoice_format import GetInvoiceFormat
from ...models.get_invoice_response_200 import GetInvoiceResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    invoice_id: str,
    *,
    format_: GetInvoiceFormat | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_

    params["format"] = json_format_


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/invoices/{invoice_id}".format(invoice_id=quote(str(invoice_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetInvoiceResponse200 | None:
    if response.status_code == 200:
        response_200 = GetInvoiceResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetInvoiceResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    format_: GetInvoiceFormat | Unset = UNSET,

) -> Response[Error | GetInvoiceResponse200]:
    """ Get Invoice

     >**Required Scope(s):** billing:read

    Returns the full details of one invoice. It shows what is paid, what is
    owed and what a dispute holds. It shows any card or direct debit charge
    still processing. It lists every line, with the service, end user and
    period it bills and the rows behind it.

    `amountDue` is what is still owed now for this invoice's own charges. An
    older unpaid invoice is not in it. While `amountInFlight` is more than
    zero, a charge is already under way. Do not pay the same invoice again in
    the portal.

    ### One invoice as CSV

    Set `format=csv` for the invoice's lines as `text/csv`, one row per line.
    Each row has the invoice number and dates. The money is in
    `unitPriceExGst`, `unitPriceGst`, `unitPriceIncGst`, `totalExGst`,
    `totalGst` and `totalIncGst`. The lines' `totalIncGst` add up to the
    invoice's. No cell begins with a character a spreadsheet reads as a
    formula. Any other `format` returns `422`.

    Args:
        invoice_id (str):
        format_ (GetInvoiceFormat | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetInvoiceResponse200]
     """


    kwargs = _get_kwargs(
        invoice_id=invoice_id,
format_=format_,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    format_: GetInvoiceFormat | Unset = UNSET,

) -> Error | GetInvoiceResponse200 | None:
    """ Get Invoice

     >**Required Scope(s):** billing:read

    Returns the full details of one invoice. It shows what is paid, what is
    owed and what a dispute holds. It shows any card or direct debit charge
    still processing. It lists every line, with the service, end user and
    period it bills and the rows behind it.

    `amountDue` is what is still owed now for this invoice's own charges. An
    older unpaid invoice is not in it. While `amountInFlight` is more than
    zero, a charge is already under way. Do not pay the same invoice again in
    the portal.

    ### One invoice as CSV

    Set `format=csv` for the invoice's lines as `text/csv`, one row per line.
    Each row has the invoice number and dates. The money is in
    `unitPriceExGst`, `unitPriceGst`, `unitPriceIncGst`, `totalExGst`,
    `totalGst` and `totalIncGst`. The lines' `totalIncGst` add up to the
    invoice's. No cell begins with a character a spreadsheet reads as a
    formula. Any other `format` returns `422`.

    Args:
        invoice_id (str):
        format_ (GetInvoiceFormat | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetInvoiceResponse200
     """


    return sync_detailed(
        invoice_id=invoice_id,
client=client,
format_=format_,

    ).parsed

async def asyncio_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    format_: GetInvoiceFormat | Unset = UNSET,

) -> Response[Error | GetInvoiceResponse200]:
    """ Get Invoice

     >**Required Scope(s):** billing:read

    Returns the full details of one invoice. It shows what is paid, what is
    owed and what a dispute holds. It shows any card or direct debit charge
    still processing. It lists every line, with the service, end user and
    period it bills and the rows behind it.

    `amountDue` is what is still owed now for this invoice's own charges. An
    older unpaid invoice is not in it. While `amountInFlight` is more than
    zero, a charge is already under way. Do not pay the same invoice again in
    the portal.

    ### One invoice as CSV

    Set `format=csv` for the invoice's lines as `text/csv`, one row per line.
    Each row has the invoice number and dates. The money is in
    `unitPriceExGst`, `unitPriceGst`, `unitPriceIncGst`, `totalExGst`,
    `totalGst` and `totalIncGst`. The lines' `totalIncGst` add up to the
    invoice's. No cell begins with a character a spreadsheet reads as a
    formula. Any other `format` returns `422`.

    Args:
        invoice_id (str):
        format_ (GetInvoiceFormat | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetInvoiceResponse200]
     """


    kwargs = _get_kwargs(
        invoice_id=invoice_id,
format_=format_,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    format_: GetInvoiceFormat | Unset = UNSET,

) -> Error | GetInvoiceResponse200 | None:
    """ Get Invoice

     >**Required Scope(s):** billing:read

    Returns the full details of one invoice. It shows what is paid, what is
    owed and what a dispute holds. It shows any card or direct debit charge
    still processing. It lists every line, with the service, end user and
    period it bills and the rows behind it.

    `amountDue` is what is still owed now for this invoice's own charges. An
    older unpaid invoice is not in it. While `amountInFlight` is more than
    zero, a charge is already under way. Do not pay the same invoice again in
    the portal.

    ### One invoice as CSV

    Set `format=csv` for the invoice's lines as `text/csv`, one row per line.
    Each row has the invoice number and dates. The money is in
    `unitPriceExGst`, `unitPriceGst`, `unitPriceIncGst`, `totalExGst`,
    `totalGst` and `totalIncGst`. The lines' `totalIncGst` add up to the
    invoice's. No cell begins with a character a spreadsheet reads as a
    formula. Any other `format` returns `422`.

    Args:
        invoice_id (str):
        format_ (GetInvoiceFormat | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetInvoiceResponse200
     """


    return (await asyncio_detailed(
        invoice_id=invoice_id,
client=client,
format_=format_,

    )).parsed
