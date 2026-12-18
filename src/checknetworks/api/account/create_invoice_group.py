from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_invoice_group_response_201 import CreateInvoiceGroupResponse201
from ...models.error import Error
from ...models.invoice_group_input import InvoiceGroupInput
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: InvoiceGroupInput,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/account/invoice-groups",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateInvoiceGroupResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateInvoiceGroupResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateInvoiceGroupResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: InvoiceGroupInput,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateInvoiceGroupResponse201 | Error]:
    """ Create Invoice Group

     >**Required Scope(s):** billing:update

    Adds a group to our invoice. A name that is already used answers `422`.
    Case does not matter. The group applies from the next invoice.

    Args:
        idempotency_key (str | Unset):
        body (InvoiceGroupInput): A group's fields. On create, `name` is required. On update, only
            the fields you send change. A blank or null description, PO or cost centre clears it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateInvoiceGroupResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: InvoiceGroupInput,
    idempotency_key: str | Unset = UNSET,

) -> CreateInvoiceGroupResponse201 | Error | None:
    """ Create Invoice Group

     >**Required Scope(s):** billing:update

    Adds a group to our invoice. A name that is already used answers `422`.
    Case does not matter. The group applies from the next invoice.

    Args:
        idempotency_key (str | Unset):
        body (InvoiceGroupInput): A group's fields. On create, `name` is required. On update, only
            the fields you send change. A blank or null description, PO or cost centre clears it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateInvoiceGroupResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: InvoiceGroupInput,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateInvoiceGroupResponse201 | Error]:
    """ Create Invoice Group

     >**Required Scope(s):** billing:update

    Adds a group to our invoice. A name that is already used answers `422`.
    Case does not matter. The group applies from the next invoice.

    Args:
        idempotency_key (str | Unset):
        body (InvoiceGroupInput): A group's fields. On create, `name` is required. On update, only
            the fields you send change. A blank or null description, PO or cost centre clears it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateInvoiceGroupResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: InvoiceGroupInput,
    idempotency_key: str | Unset = UNSET,

) -> CreateInvoiceGroupResponse201 | Error | None:
    """ Create Invoice Group

     >**Required Scope(s):** billing:update

    Adds a group to our invoice. A name that is already used answers `422`.
    Case does not matter. The group applies from the next invoice.

    Args:
        idempotency_key (str | Unset):
        body (InvoiceGroupInput): A group's fields. On create, `name` is required. On update, only
            the fields you send change. A blank or null description, PO or cost centre clears it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateInvoiceGroupResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
