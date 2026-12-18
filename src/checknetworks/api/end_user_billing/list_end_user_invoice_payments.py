from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_end_user_invoice_payments_response_200 import ListEndUserInvoicePaymentsResponse200
from typing import cast



def _get_kwargs(
    invoice_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/end-users/invoices/{invoice_id}/payments".format(invoice_id=quote(str(invoice_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListEndUserInvoicePaymentsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListEndUserInvoicePaymentsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListEndUserInvoicePaymentsResponse200]:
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

) -> Response[Error | ListEndUserInvoicePaymentsResponse200]:
    """ List Payments on an End-User Invoice

     >**Required Scope(s):** retail:read

    Lists the payments applied to this invoice, oldest first. Payments
    settle an end user's invoices oldest first. One payment can therefore
    be part-applied here and part to another invoice. `appliedToInvoice` is
    this invoice's part. A payment that was later reversed is left off.

    Args:
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListEndUserInvoicePaymentsResponse200]
     """


    kwargs = _get_kwargs(
        invoice_id=invoice_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    invoice_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | ListEndUserInvoicePaymentsResponse200 | None:
    """ List Payments on an End-User Invoice

     >**Required Scope(s):** retail:read

    Lists the payments applied to this invoice, oldest first. Payments
    settle an end user's invoices oldest first. One payment can therefore
    be part-applied here and part to another invoice. `appliedToInvoice` is
    this invoice's part. A payment that was later reversed is left off.

    Args:
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListEndUserInvoicePaymentsResponse200
     """


    return sync_detailed(
        invoice_id=invoice_id,
client=client,

    ).parsed

async def asyncio_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | ListEndUserInvoicePaymentsResponse200]:
    """ List Payments on an End-User Invoice

     >**Required Scope(s):** retail:read

    Lists the payments applied to this invoice, oldest first. Payments
    settle an end user's invoices oldest first. One payment can therefore
    be part-applied here and part to another invoice. `appliedToInvoice` is
    this invoice's part. A payment that was later reversed is left off.

    Args:
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListEndUserInvoicePaymentsResponse200]
     """


    kwargs = _get_kwargs(
        invoice_id=invoice_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    invoice_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | ListEndUserInvoicePaymentsResponse200 | None:
    """ List Payments on an End-User Invoice

     >**Required Scope(s):** retail:read

    Lists the payments applied to this invoice, oldest first. Payments
    settle an end user's invoices oldest first. One payment can therefore
    be part-applied here and part to another invoice. `appliedToInvoice` is
    this invoice's part. A payment that was later reversed is left off.

    Args:
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListEndUserInvoicePaymentsResponse200
     """


    return (await asyncio_detailed(
        invoice_id=invoice_id,
client=client,

    )).parsed
