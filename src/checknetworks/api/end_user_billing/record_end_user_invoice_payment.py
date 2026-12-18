from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.record_end_user_invoice_payment_body import RecordEndUserInvoicePaymentBody
from ...models.record_end_user_invoice_payment_response_200 import RecordEndUserInvoicePaymentResponse200
from ...models.record_end_user_invoice_payment_response_201 import RecordEndUserInvoicePaymentResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    invoice_id: str,
    *,
    body: RecordEndUserInvoicePaymentBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/invoices/{invoice_id}/payments".format(invoice_id=quote(str(invoice_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RecordEndUserInvoicePaymentResponse200 | RecordEndUserInvoicePaymentResponse201 | None:
    if response.status_code == 200:
        response_200 = RecordEndUserInvoicePaymentResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 201:
        response_201 = RecordEndUserInvoicePaymentResponse201.from_dict(response.json())



        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | RecordEndUserInvoicePaymentResponse200 | RecordEndUserInvoicePaymentResponse201]:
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
    body: RecordEndUserInvoicePaymentBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RecordEndUserInvoicePaymentResponse200 | RecordEndUserInvoicePaymentResponse201]:
    """ Record a Payment on an End-User Invoice

     >**Required Scope(s):** retail:create

    Records money the end user paid you outside the portal against an
    issued invoice, as **Record Payment** does in the portal. It comes off
    what they owe. Anything over the invoice's balance stays on their
    account as credit. Send an `Idempotency-Key`. It names the payment, so a
    retry with the same key records it once and answers 200 with
    `duplicate: true`.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (RecordEndUserInvoicePaymentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordEndUserInvoicePaymentResponse200 | RecordEndUserInvoicePaymentResponse201]
     """


    kwargs = _get_kwargs(
        invoice_id=invoice_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    body: RecordEndUserInvoicePaymentBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | RecordEndUserInvoicePaymentResponse200 | RecordEndUserInvoicePaymentResponse201 | None:
    """ Record a Payment on an End-User Invoice

     >**Required Scope(s):** retail:create

    Records money the end user paid you outside the portal against an
    issued invoice, as **Record Payment** does in the portal. It comes off
    what they owe. Anything over the invoice's balance stays on their
    account as credit. Send an `Idempotency-Key`. It names the payment, so a
    retry with the same key records it once and answers 200 with
    `duplicate: true`.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (RecordEndUserInvoicePaymentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordEndUserInvoicePaymentResponse200 | RecordEndUserInvoicePaymentResponse201
     """


    return sync_detailed(
        invoice_id=invoice_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    body: RecordEndUserInvoicePaymentBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RecordEndUserInvoicePaymentResponse200 | RecordEndUserInvoicePaymentResponse201]:
    """ Record a Payment on an End-User Invoice

     >**Required Scope(s):** retail:create

    Records money the end user paid you outside the portal against an
    issued invoice, as **Record Payment** does in the portal. It comes off
    what they owe. Anything over the invoice's balance stays on their
    account as credit. Send an `Idempotency-Key`. It names the payment, so a
    retry with the same key records it once and answers 200 with
    `duplicate: true`.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (RecordEndUserInvoicePaymentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordEndUserInvoicePaymentResponse200 | RecordEndUserInvoicePaymentResponse201]
     """


    kwargs = _get_kwargs(
        invoice_id=invoice_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    body: RecordEndUserInvoicePaymentBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | RecordEndUserInvoicePaymentResponse200 | RecordEndUserInvoicePaymentResponse201 | None:
    """ Record a Payment on an End-User Invoice

     >**Required Scope(s):** retail:create

    Records money the end user paid you outside the portal against an
    issued invoice, as **Record Payment** does in the portal. It comes off
    what they owe. Anything over the invoice's balance stays on their
    account as credit. Send an `Idempotency-Key`. It names the payment, so a
    retry with the same key records it once and answers 200 with
    `duplicate: true`.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (RecordEndUserInvoicePaymentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordEndUserInvoicePaymentResponse200 | RecordEndUserInvoicePaymentResponse201
     """


    return (await asyncio_detailed(
        invoice_id=invoice_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
