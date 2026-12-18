from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_invoice_disputes_for_invoice_response_200 import ListInvoiceDisputesForInvoiceResponse200
from typing import cast



def _get_kwargs(
    invoice_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/invoices/{invoice_id}/disputes".format(invoice_id=quote(str(invoice_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListInvoiceDisputesForInvoiceResponse200 | None:
    if response.status_code == 200:
        response_200 = ListInvoiceDisputesForInvoiceResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListInvoiceDisputesForInvoiceResponse200]:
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

) -> Response[Error | ListInvoiceDisputesForInvoiceResponse200]:
    """ List Disputes On An Invoice

     >**Required Scope(s):** billing:read

    Returns the disputes on one invoice, and whether you can raise another. It
    shows how much is still disputable and when the window closes. `refusal`
    says why not when `canDispute` is false. While invoice disputes are
    switched off, this answers `404`.

    Args:
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListInvoiceDisputesForInvoiceResponse200]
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

) -> Error | ListInvoiceDisputesForInvoiceResponse200 | None:
    """ List Disputes On An Invoice

     >**Required Scope(s):** billing:read

    Returns the disputes on one invoice, and whether you can raise another. It
    shows how much is still disputable and when the window closes. `refusal`
    says why not when `canDispute` is false. While invoice disputes are
    switched off, this answers `404`.

    Args:
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListInvoiceDisputesForInvoiceResponse200
     """


    return sync_detailed(
        invoice_id=invoice_id,
client=client,

    ).parsed

async def asyncio_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | ListInvoiceDisputesForInvoiceResponse200]:
    """ List Disputes On An Invoice

     >**Required Scope(s):** billing:read

    Returns the disputes on one invoice, and whether you can raise another. It
    shows how much is still disputable and when the window closes. `refusal`
    says why not when `canDispute` is false. While invoice disputes are
    switched off, this answers `404`.

    Args:
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListInvoiceDisputesForInvoiceResponse200]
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

) -> Error | ListInvoiceDisputesForInvoiceResponse200 | None:
    """ List Disputes On An Invoice

     >**Required Scope(s):** billing:read

    Returns the disputes on one invoice, and whether you can raise another. It
    shows how much is still disputable and when the window closes. `refusal`
    says why not when `canDispute` is false. While invoice disputes are
    switched off, this answers `404`.

    Args:
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListInvoiceDisputesForInvoiceResponse200
     """


    return (await asyncio_detailed(
        invoice_id=invoice_id,
client=client,

    )).parsed
