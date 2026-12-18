from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.resend_end_user_invoice_response_200 import ResendEndUserInvoiceResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    invoice_id: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/invoices/{invoice_id}/resend".format(invoice_id=quote(str(invoice_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ResendEndUserInvoiceResponse200 | None:
    if response.status_code == 200:
        response_200 = ResendEndUserInvoiceResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ResendEndUserInvoiceResponse200]:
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
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ResendEndUserInvoiceResponse200]:
    """ Resend End-User Invoice

     >**Required Scope(s):** retail:update

    Sends an issued or paid invoice again. It is the same email the bill run
    sent. It goes to the end user's billing email address, or to their email
    address if they have no billing one.

    The call takes no address. A body that names one (`to`, `email`, `cc`,
    `bcc` or `recipient`) answers 422, so an invoice never goes anywhere
    else. You can resend an invoice three times an hour. A fourth resend
    answers 422 and says when to try again.

    For an end user with a family violence safety record, the email goes to
    the safe email on that record. Where the method agreed with them does
    not allow email, we send nothing and the call answers 422 saying so. We
    tell our team to deliver the invoice the agreed way.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResendEndUserInvoiceResponse200]
     """


    kwargs = _get_kwargs(
        invoice_id=invoice_id,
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
    idempotency_key: str | Unset = UNSET,

) -> Error | ResendEndUserInvoiceResponse200 | None:
    """ Resend End-User Invoice

     >**Required Scope(s):** retail:update

    Sends an issued or paid invoice again. It is the same email the bill run
    sent. It goes to the end user's billing email address, or to their email
    address if they have no billing one.

    The call takes no address. A body that names one (`to`, `email`, `cc`,
    `bcc` or `recipient`) answers 422, so an invoice never goes anywhere
    else. You can resend an invoice three times an hour. A fourth resend
    answers 422 and says when to try again.

    For an end user with a family violence safety record, the email goes to
    the safe email on that record. Where the method agreed with them does
    not allow email, we send nothing and the call answers 422 saying so. We
    tell our team to deliver the invoice the agreed way.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResendEndUserInvoiceResponse200
     """


    return sync_detailed(
        invoice_id=invoice_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ResendEndUserInvoiceResponse200]:
    """ Resend End-User Invoice

     >**Required Scope(s):** retail:update

    Sends an issued or paid invoice again. It is the same email the bill run
    sent. It goes to the end user's billing email address, or to their email
    address if they have no billing one.

    The call takes no address. A body that names one (`to`, `email`, `cc`,
    `bcc` or `recipient`) answers 422, so an invoice never goes anywhere
    else. You can resend an invoice three times an hour. A fourth resend
    answers 422 and says when to try again.

    For an end user with a family violence safety record, the email goes to
    the safe email on that record. Where the method agreed with them does
    not allow email, we send nothing and the call answers 422 saying so. We
    tell our team to deliver the invoice the agreed way.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResendEndUserInvoiceResponse200]
     """


    kwargs = _get_kwargs(
        invoice_id=invoice_id,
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
    idempotency_key: str | Unset = UNSET,

) -> Error | ResendEndUserInvoiceResponse200 | None:
    """ Resend End-User Invoice

     >**Required Scope(s):** retail:update

    Sends an issued or paid invoice again. It is the same email the bill run
    sent. It goes to the end user's billing email address, or to their email
    address if they have no billing one.

    The call takes no address. A body that names one (`to`, `email`, `cc`,
    `bcc` or `recipient`) answers 422, so an invoice never goes anywhere
    else. You can resend an invoice three times an hour. A fourth resend
    answers 422 and says when to try again.

    For an end user with a family violence safety record, the email goes to
    the safe email on that record. Where the method agreed with them does
    not allow email, we send nothing and the call answers 422 saying so. We
    tell our team to deliver the invoice the agreed way.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResendEndUserInvoiceResponse200
     """


    return (await asyncio_detailed(
        invoice_id=invoice_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
