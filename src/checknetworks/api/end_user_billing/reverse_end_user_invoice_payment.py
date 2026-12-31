from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.reverse_end_user_invoice_payment_body import ReverseEndUserInvoicePaymentBody
from ...models.reverse_end_user_invoice_payment_response_200 import ReverseEndUserInvoicePaymentResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    invoice_id: str,
    payment_id: UUID,
    *,
    body: ReverseEndUserInvoicePaymentBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/invoices/{invoice_id}/payments/{payment_id}/reverse".format(invoice_id=quote(str(invoice_id), safe=""),payment_id=quote(str(payment_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ReverseEndUserInvoicePaymentResponse200 | None:
    if response.status_code == 200:
        response_200 = ReverseEndUserInvoicePaymentResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ReverseEndUserInvoicePaymentResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    invoice_id: str,
    payment_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ReverseEndUserInvoicePaymentBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ReverseEndUserInvoicePaymentResponse200]:
    """ Reverse a Payment You Recorded

     >**Required Scope(s):** retail:update

    Takes back a payment you recorded, as **Reverse** does in the portal: a
    transfer the bank took back, a cheque that bounced, or one recorded by
    mistake. The end user owes the money again, and an invoice it had paid
    is open again. `endUser.payment.failed` is sent with `source` set to
    `recorded`.

    Only a payment with `method` set to `recorded` can be reversed here. One
    your payment gateway took is reversed at the gateway, and a call for it
    answers 422 on `payment`.

    Payments settle an end user's invoices oldest first, so the invoice open
    again may be another of theirs. A payment already reversed answers 200
    with `duplicate: true`, and changes nothing.

    Args:
        invoice_id (str):
        payment_id (UUID):
        idempotency_key (str | Unset):
        body (ReverseEndUserInvoicePaymentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReverseEndUserInvoicePaymentResponse200]
     """


    kwargs = _get_kwargs(
        invoice_id=invoice_id,
payment_id=payment_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    invoice_id: str,
    payment_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ReverseEndUserInvoicePaymentBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | ReverseEndUserInvoicePaymentResponse200 | None:
    """ Reverse a Payment You Recorded

     >**Required Scope(s):** retail:update

    Takes back a payment you recorded, as **Reverse** does in the portal: a
    transfer the bank took back, a cheque that bounced, or one recorded by
    mistake. The end user owes the money again, and an invoice it had paid
    is open again. `endUser.payment.failed` is sent with `source` set to
    `recorded`.

    Only a payment with `method` set to `recorded` can be reversed here. One
    your payment gateway took is reversed at the gateway, and a call for it
    answers 422 on `payment`.

    Payments settle an end user's invoices oldest first, so the invoice open
    again may be another of theirs. A payment already reversed answers 200
    with `duplicate: true`, and changes nothing.

    Args:
        invoice_id (str):
        payment_id (UUID):
        idempotency_key (str | Unset):
        body (ReverseEndUserInvoicePaymentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReverseEndUserInvoicePaymentResponse200
     """


    return sync_detailed(
        invoice_id=invoice_id,
payment_id=payment_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    invoice_id: str,
    payment_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ReverseEndUserInvoicePaymentBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ReverseEndUserInvoicePaymentResponse200]:
    """ Reverse a Payment You Recorded

     >**Required Scope(s):** retail:update

    Takes back a payment you recorded, as **Reverse** does in the portal: a
    transfer the bank took back, a cheque that bounced, or one recorded by
    mistake. The end user owes the money again, and an invoice it had paid
    is open again. `endUser.payment.failed` is sent with `source` set to
    `recorded`.

    Only a payment with `method` set to `recorded` can be reversed here. One
    your payment gateway took is reversed at the gateway, and a call for it
    answers 422 on `payment`.

    Payments settle an end user's invoices oldest first, so the invoice open
    again may be another of theirs. A payment already reversed answers 200
    with `duplicate: true`, and changes nothing.

    Args:
        invoice_id (str):
        payment_id (UUID):
        idempotency_key (str | Unset):
        body (ReverseEndUserInvoicePaymentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReverseEndUserInvoicePaymentResponse200]
     """


    kwargs = _get_kwargs(
        invoice_id=invoice_id,
payment_id=payment_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    invoice_id: str,
    payment_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ReverseEndUserInvoicePaymentBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | ReverseEndUserInvoicePaymentResponse200 | None:
    """ Reverse a Payment You Recorded

     >**Required Scope(s):** retail:update

    Takes back a payment you recorded, as **Reverse** does in the portal: a
    transfer the bank took back, a cheque that bounced, or one recorded by
    mistake. The end user owes the money again, and an invoice it had paid
    is open again. `endUser.payment.failed` is sent with `source` set to
    `recorded`.

    Only a payment with `method` set to `recorded` can be reversed here. One
    your payment gateway took is reversed at the gateway, and a call for it
    answers 422 on `payment`.

    Payments settle an end user's invoices oldest first, so the invoice open
    again may be another of theirs. A payment already reversed answers 200
    with `duplicate: true`, and changes nothing.

    Args:
        invoice_id (str):
        payment_id (UUID):
        idempotency_key (str | Unset):
        body (ReverseEndUserInvoicePaymentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReverseEndUserInvoicePaymentResponse200
     """


    return (await asyncio_detailed(
        invoice_id=invoice_id,
payment_id=payment_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
