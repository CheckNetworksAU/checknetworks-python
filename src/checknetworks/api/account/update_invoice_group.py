from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.invoice_group_input import InvoiceGroupInput
from ...models.update_invoice_group_response_200 import UpdateInvoiceGroupResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    group_id: UUID,
    *,
    body: InvoiceGroupInput,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/account/invoice-groups/{group_id}".format(group_id=quote(str(group_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateInvoiceGroupResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateInvoiceGroupResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateInvoiceGroupResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: UUID,
    *,
    client: AuthenticatedClient,
    body: InvoiceGroupInput,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateInvoiceGroupResponse200]:
    """ Update Invoice Group

     >**Required Scope(s):** billing:update

    Renames a group or changes its description, PO number or cost centre.
    Only the fields you send change. The change applies from the next invoice.
    Issued invoices keep the values they were issued with.

    Args:
        group_id (UUID):
        idempotency_key (str | Unset):
        body (InvoiceGroupInput): A group's fields. On create, `name` is required. On update, only
            the fields you send change. A blank or null description, PO or cost centre clears it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateInvoiceGroupResponse200]
     """


    kwargs = _get_kwargs(
        group_id=group_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    group_id: UUID,
    *,
    client: AuthenticatedClient,
    body: InvoiceGroupInput,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateInvoiceGroupResponse200 | None:
    """ Update Invoice Group

     >**Required Scope(s):** billing:update

    Renames a group or changes its description, PO number or cost centre.
    Only the fields you send change. The change applies from the next invoice.
    Issued invoices keep the values they were issued with.

    Args:
        group_id (UUID):
        idempotency_key (str | Unset):
        body (InvoiceGroupInput): A group's fields. On create, `name` is required. On update, only
            the fields you send change. A blank or null description, PO or cost centre clears it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateInvoiceGroupResponse200
     """


    return sync_detailed(
        group_id=group_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    group_id: UUID,
    *,
    client: AuthenticatedClient,
    body: InvoiceGroupInput,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateInvoiceGroupResponse200]:
    """ Update Invoice Group

     >**Required Scope(s):** billing:update

    Renames a group or changes its description, PO number or cost centre.
    Only the fields you send change. The change applies from the next invoice.
    Issued invoices keep the values they were issued with.

    Args:
        group_id (UUID):
        idempotency_key (str | Unset):
        body (InvoiceGroupInput): A group's fields. On create, `name` is required. On update, only
            the fields you send change. A blank or null description, PO or cost centre clears it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateInvoiceGroupResponse200]
     """


    kwargs = _get_kwargs(
        group_id=group_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    group_id: UUID,
    *,
    client: AuthenticatedClient,
    body: InvoiceGroupInput,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateInvoiceGroupResponse200 | None:
    """ Update Invoice Group

     >**Required Scope(s):** billing:update

    Renames a group or changes its description, PO number or cost centre.
    Only the fields you send change. The change applies from the next invoice.
    Issued invoices keep the values they were issued with.

    Args:
        group_id (UUID):
        idempotency_key (str | Unset):
        body (InvoiceGroupInput): A group's fields. On create, `name` is required. On update, only
            the fields you send change. A blank or null description, PO or cost centre clears it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateInvoiceGroupResponse200
     """


    return (await asyncio_detailed(
        group_id=group_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
