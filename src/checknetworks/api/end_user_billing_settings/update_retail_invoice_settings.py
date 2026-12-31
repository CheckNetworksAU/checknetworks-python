from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_retail_invoice_settings_body import UpdateRetailInvoiceSettingsBody
from ...models.update_retail_invoice_settings_response_200 import UpdateRetailInvoiceSettingsResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    body: UpdateRetailInvoiceSettingsBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    json_brand: str | Unset = UNSET
    if not isinstance(brand, Unset):
        json_brand = str(brand)
    params["brand"] = json_brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/retail/settings",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateRetailInvoiceSettingsResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateRetailInvoiceSettingsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateRetailInvoiceSettingsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: UpdateRetailInvoiceSettingsBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateRetailInvoiceSettingsResponse200]:
    """ Change Invoice Settings

     >**Required Scope(s):** retail:update

    Changes any of your end-user invoice settings. Send only the fields to
    change. Send null to clear a field that can be blank. The next end-user
    invoice uses the new values.

    The running invoice number changes only when you send
    `invoiceNextNumber`. Each bill run moves it on, so a PATCH of any other
    field never winds it back.

    `billingDayRule` is for your new end users. One you have already billed
    keeps their day: move them with `billingDay` on
    `/end-users/{endUser}/settings`. The rule `fixed` needs a `billingDay`,
    and a `billingDay` with any other rule answers 422.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (UpdateRetailInvoiceSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateRetailInvoiceSettingsResponse200]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: UpdateRetailInvoiceSettingsBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateRetailInvoiceSettingsResponse200 | None:
    """ Change Invoice Settings

     >**Required Scope(s):** retail:update

    Changes any of your end-user invoice settings. Send only the fields to
    change. Send null to clear a field that can be blank. The next end-user
    invoice uses the new values.

    The running invoice number changes only when you send
    `invoiceNextNumber`. Each bill run moves it on, so a PATCH of any other
    field never winds it back.

    `billingDayRule` is for your new end users. One you have already billed
    keeps their day: move them with `billingDay` on
    `/end-users/{endUser}/settings`. The rule `fixed` needs a `billingDay`,
    and a `billingDay` with any other rule answers 422.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (UpdateRetailInvoiceSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateRetailInvoiceSettingsResponse200
     """


    return sync_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: UpdateRetailInvoiceSettingsBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateRetailInvoiceSettingsResponse200]:
    """ Change Invoice Settings

     >**Required Scope(s):** retail:update

    Changes any of your end-user invoice settings. Send only the fields to
    change. Send null to clear a field that can be blank. The next end-user
    invoice uses the new values.

    The running invoice number changes only when you send
    `invoiceNextNumber`. Each bill run moves it on, so a PATCH of any other
    field never winds it back.

    `billingDayRule` is for your new end users. One you have already billed
    keeps their day: move them with `billingDay` on
    `/end-users/{endUser}/settings`. The rule `fixed` needs a `billingDay`,
    and a `billingDay` with any other rule answers 422.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (UpdateRetailInvoiceSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateRetailInvoiceSettingsResponse200]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: UpdateRetailInvoiceSettingsBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateRetailInvoiceSettingsResponse200 | None:
    """ Change Invoice Settings

     >**Required Scope(s):** retail:update

    Changes any of your end-user invoice settings. Send only the fields to
    change. Send null to clear a field that can be blank. The next end-user
    invoice uses the new values.

    The running invoice number changes only when you send
    `invoiceNextNumber`. Each bill run moves it on, so a PATCH of any other
    field never winds it back.

    `billingDayRule` is for your new end users. One you have already billed
    keeps their day: move them with `billingDay` on
    `/end-users/{endUser}/settings`. The rule `fixed` needs a `billingDay`,
    and a `billingDay` with any other rule answers 422.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (UpdateRetailInvoiceSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateRetailInvoiceSettingsResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
