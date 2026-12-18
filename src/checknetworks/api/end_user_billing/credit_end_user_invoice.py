from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.credit_end_user_invoice_body import CreditEndUserInvoiceBody
from ...models.credit_end_user_invoice_response_202 import CreditEndUserInvoiceResponse202
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    invoice_id: str,
    *,
    body: CreditEndUserInvoiceBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/invoices/{invoice_id}/credit-notes".format(invoice_id=quote(str(invoice_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreditEndUserInvoiceResponse202 | Error | None:
    if response.status_code == 202:
        response_202 = CreditEndUserInvoiceResponse202.from_dict(response.json())



        return response_202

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreditEndUserInvoiceResponse202 | Error]:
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
    body: CreditEndUserInvoiceBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreditEndUserInvoiceResponse202 | Error]:
    """ Credit an End-User Invoice

     >**Required Scope(s):** retail:create

    Issues a credit note against an issued or paid invoice. This is the one
    way to correct an invoice, as **Credit** does in the portal. We raise
    the credit note on our side, and the call answers 202. Once issued, it
    is listed on
    [/end-users/credit-notes](#tag/End-User-Billing/operation/list_end_user_credit_notes)
    and we email it to the end user. Asking for more than is left to credit
    answers 422 and names the amount left. 503 means billing could not be
    reached, so retry with the same `Idempotency-Key`.

    The decision is the API key's own. The key's scopes are its authority,
    and the audit log names the key, not a user.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (CreditEndUserInvoiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreditEndUserInvoiceResponse202 | Error]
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
    body: CreditEndUserInvoiceBody,
    idempotency_key: str | Unset = UNSET,

) -> CreditEndUserInvoiceResponse202 | Error | None:
    """ Credit an End-User Invoice

     >**Required Scope(s):** retail:create

    Issues a credit note against an issued or paid invoice. This is the one
    way to correct an invoice, as **Credit** does in the portal. We raise
    the credit note on our side, and the call answers 202. Once issued, it
    is listed on
    [/end-users/credit-notes](#tag/End-User-Billing/operation/list_end_user_credit_notes)
    and we email it to the end user. Asking for more than is left to credit
    answers 422 and names the amount left. 503 means billing could not be
    reached, so retry with the same `Idempotency-Key`.

    The decision is the API key's own. The key's scopes are its authority,
    and the audit log names the key, not a user.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (CreditEndUserInvoiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreditEndUserInvoiceResponse202 | Error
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
    body: CreditEndUserInvoiceBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreditEndUserInvoiceResponse202 | Error]:
    """ Credit an End-User Invoice

     >**Required Scope(s):** retail:create

    Issues a credit note against an issued or paid invoice. This is the one
    way to correct an invoice, as **Credit** does in the portal. We raise
    the credit note on our side, and the call answers 202. Once issued, it
    is listed on
    [/end-users/credit-notes](#tag/End-User-Billing/operation/list_end_user_credit_notes)
    and we email it to the end user. Asking for more than is left to credit
    answers 422 and names the amount left. 503 means billing could not be
    reached, so retry with the same `Idempotency-Key`.

    The decision is the API key's own. The key's scopes are its authority,
    and the audit log names the key, not a user.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (CreditEndUserInvoiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreditEndUserInvoiceResponse202 | Error]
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
    body: CreditEndUserInvoiceBody,
    idempotency_key: str | Unset = UNSET,

) -> CreditEndUserInvoiceResponse202 | Error | None:
    """ Credit an End-User Invoice

     >**Required Scope(s):** retail:create

    Issues a credit note against an issued or paid invoice. This is the one
    way to correct an invoice, as **Credit** does in the portal. We raise
    the credit note on our side, and the call answers 202. Once issued, it
    is listed on
    [/end-users/credit-notes](#tag/End-User-Billing/operation/list_end_user_credit_notes)
    and we email it to the end user. Asking for more than is left to credit
    answers 422 and names the amount left. 503 means billing could not be
    reached, so retry with the same `Idempotency-Key`.

    The decision is the API key's own. The key's scopes are its authority,
    and the audit log names the key, not a user.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (CreditEndUserInvoiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreditEndUserInvoiceResponse202 | Error
     """


    return (await asyncio_detailed(
        invoice_id=invoice_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
