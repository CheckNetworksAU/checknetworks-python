from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.raise_invoice_dispute_body import RaiseInvoiceDisputeBody
from ...models.raise_invoice_dispute_response_201 import RaiseInvoiceDisputeResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    invoice_id: str,
    *,
    body: RaiseInvoiceDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/account/invoices/{invoice_id}/disputes".format(invoice_id=quote(str(invoice_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RaiseInvoiceDisputeResponse201 | None:
    if response.status_code == 201:
        response_201 = RaiseInvoiceDisputeResponse201.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | RaiseInvoiceDisputeResponse201]:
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
    body: RaiseInvoiceDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RaiseInvoiceDisputeResponse201]:
    """ Raise Invoice Dispute

     >**Required Scope(s):** billing:update

    Disputes all or part of an invoice, or one line of it, as the portal does.
    While the dispute is open, we hold the disputed amount off collection and
    reminders, and we open a support ticket. Past the dispute window, or for
    more than is disputable, this answers `422` naming `amount` or `reason`.
    This never takes or refunds a payment.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (RaiseInvoiceDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RaiseInvoiceDisputeResponse201]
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
    body: RaiseInvoiceDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | RaiseInvoiceDisputeResponse201 | None:
    """ Raise Invoice Dispute

     >**Required Scope(s):** billing:update

    Disputes all or part of an invoice, or one line of it, as the portal does.
    While the dispute is open, we hold the disputed amount off collection and
    reminders, and we open a support ticket. Past the dispute window, or for
    more than is disputable, this answers `422` naming `amount` or `reason`.
    This never takes or refunds a payment.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (RaiseInvoiceDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RaiseInvoiceDisputeResponse201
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
    body: RaiseInvoiceDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RaiseInvoiceDisputeResponse201]:
    """ Raise Invoice Dispute

     >**Required Scope(s):** billing:update

    Disputes all or part of an invoice, or one line of it, as the portal does.
    While the dispute is open, we hold the disputed amount off collection and
    reminders, and we open a support ticket. Past the dispute window, or for
    more than is disputable, this answers `422` naming `amount` or `reason`.
    This never takes or refunds a payment.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (RaiseInvoiceDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RaiseInvoiceDisputeResponse201]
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
    body: RaiseInvoiceDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | RaiseInvoiceDisputeResponse201 | None:
    """ Raise Invoice Dispute

     >**Required Scope(s):** billing:update

    Disputes all or part of an invoice, or one line of it, as the portal does.
    While the dispute is open, we hold the disputed amount off collection and
    reminders, and we open a support ticket. Past the dispute window, or for
    more than is disputable, this answers `422` naming `amount` or `reason`.
    This never takes or refunds a payment.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (RaiseInvoiceDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RaiseInvoiceDisputeResponse201
     """


    return (await asyncio_detailed(
        invoice_id=invoice_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
