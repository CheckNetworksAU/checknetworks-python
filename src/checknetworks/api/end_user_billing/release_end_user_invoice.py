from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.release_end_user_invoice_response_202 import ReleaseEndUserInvoiceResponse202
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
        "url": "/end-users/invoice-approvals/{invoice_id}/release".format(invoice_id=quote(str(invoice_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ReleaseEndUserInvoiceResponse202 | None:
    if response.status_code == 202:
        response_202 = ReleaseEndUserInvoiceResponse202.from_dict(response.json())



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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ReleaseEndUserInvoiceResponse202]:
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

) -> Response[Error | ReleaseEndUserInvoiceResponse202]:
    """ Release a Held End-User Invoice

     >**Required Scope(s):** retail:update

    Issues and sends a held invoice as it stands. What had no price is not
    on it. The release runs on our side, and the call answers 202. The
    invoice then appears on `/end-users/invoices`. An invoice that is no
    longer held, is already being released or rerun, or waits only for your
    `missingDetails`, answers 409. One with `missingDetails` as well stays
    held after its release, and we send it once you have added them. 503
    means billing could not be reached, so retry. It is the API key's own
    decision, and the audit log names the key.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReleaseEndUserInvoiceResponse202]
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

) -> Error | ReleaseEndUserInvoiceResponse202 | None:
    """ Release a Held End-User Invoice

     >**Required Scope(s):** retail:update

    Issues and sends a held invoice as it stands. What had no price is not
    on it. The release runs on our side, and the call answers 202. The
    invoice then appears on `/end-users/invoices`. An invoice that is no
    longer held, is already being released or rerun, or waits only for your
    `missingDetails`, answers 409. One with `missingDetails` as well stays
    held after its release, and we send it once you have added them. 503
    means billing could not be reached, so retry. It is the API key's own
    decision, and the audit log names the key.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReleaseEndUserInvoiceResponse202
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

) -> Response[Error | ReleaseEndUserInvoiceResponse202]:
    """ Release a Held End-User Invoice

     >**Required Scope(s):** retail:update

    Issues and sends a held invoice as it stands. What had no price is not
    on it. The release runs on our side, and the call answers 202. The
    invoice then appears on `/end-users/invoices`. An invoice that is no
    longer held, is already being released or rerun, or waits only for your
    `missingDetails`, answers 409. One with `missingDetails` as well stays
    held after its release, and we send it once you have added them. 503
    means billing could not be reached, so retry. It is the API key's own
    decision, and the audit log names the key.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReleaseEndUserInvoiceResponse202]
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

) -> Error | ReleaseEndUserInvoiceResponse202 | None:
    """ Release a Held End-User Invoice

     >**Required Scope(s):** retail:update

    Issues and sends a held invoice as it stands. What had no price is not
    on it. The release runs on our side, and the call answers 202. The
    invoice then appears on `/end-users/invoices`. An invoice that is no
    longer held, is already being released or rerun, or waits only for your
    `missingDetails`, answers 409. One with `missingDetails` as well stays
    held after its release, and we send it once you have added them. 503
    means billing could not be reached, so retry. It is the API key's own
    decision, and the audit log names the key.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReleaseEndUserInvoiceResponse202
     """


    return (await asyncio_detailed(
        invoice_id=invoice_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
