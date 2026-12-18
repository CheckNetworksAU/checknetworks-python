from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.patch_account_billing_details_body import PatchAccountBillingDetailsBody
from ...models.patch_account_billing_details_response_200 import PatchAccountBillingDetailsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PatchAccountBillingDetailsBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/account/billing-details",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PatchAccountBillingDetailsResponse200 | None:
    if response.status_code == 200:
        response_200 = PatchAccountBillingDetailsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PatchAccountBillingDetailsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PatchAccountBillingDetailsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchAccountBillingDetailsResponse200]:
    """ Update Billing Details

     >**Required Scope(s):** account:update

    Changes the address printed on our invoices to you, your billing contact,
    or both. It works as the Company Details page does in the portal, with the
    same rules. A state is one of ACT, NSW, NT, QLD, SA, TAS, VIC or WA. A
    postcode is four digits. An email is a valid address.

    Only what you send changes. A field you leave out of `billingAddress` or
    `billingContact` keeps its value. A field you send as `null` is cleared. A
    billing contact with every field cleared is removed. We record each change
    in your account's audit log against this API key.

    You change your legal name, ABN, ACN and trading name through support, not
    here. Sending `entityDetails` is refused with 422.

    Args:
        idempotency_key (str | Unset):
        body (PatchAccountBillingDetailsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchAccountBillingDetailsResponse200]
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
    body: PatchAccountBillingDetailsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchAccountBillingDetailsResponse200 | None:
    """ Update Billing Details

     >**Required Scope(s):** account:update

    Changes the address printed on our invoices to you, your billing contact,
    or both. It works as the Company Details page does in the portal, with the
    same rules. A state is one of ACT, NSW, NT, QLD, SA, TAS, VIC or WA. A
    postcode is four digits. An email is a valid address.

    Only what you send changes. A field you leave out of `billingAddress` or
    `billingContact` keeps its value. A field you send as `null` is cleared. A
    billing contact with every field cleared is removed. We record each change
    in your account's audit log against this API key.

    You change your legal name, ABN, ACN and trading name through support, not
    here. Sending `entityDetails` is refused with 422.

    Args:
        idempotency_key (str | Unset):
        body (PatchAccountBillingDetailsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchAccountBillingDetailsResponse200
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PatchAccountBillingDetailsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchAccountBillingDetailsResponse200]:
    """ Update Billing Details

     >**Required Scope(s):** account:update

    Changes the address printed on our invoices to you, your billing contact,
    or both. It works as the Company Details page does in the portal, with the
    same rules. A state is one of ACT, NSW, NT, QLD, SA, TAS, VIC or WA. A
    postcode is four digits. An email is a valid address.

    Only what you send changes. A field you leave out of `billingAddress` or
    `billingContact` keeps its value. A field you send as `null` is cleared. A
    billing contact with every field cleared is removed. We record each change
    in your account's audit log against this API key.

    You change your legal name, ABN, ACN and trading name through support, not
    here. Sending `entityDetails` is refused with 422.

    Args:
        idempotency_key (str | Unset):
        body (PatchAccountBillingDetailsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchAccountBillingDetailsResponse200]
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
    body: PatchAccountBillingDetailsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchAccountBillingDetailsResponse200 | None:
    """ Update Billing Details

     >**Required Scope(s):** account:update

    Changes the address printed on our invoices to you, your billing contact,
    or both. It works as the Company Details page does in the portal, with the
    same rules. A state is one of ACT, NSW, NT, QLD, SA, TAS, VIC or WA. A
    postcode is four digits. An email is a valid address.

    Only what you send changes. A field you leave out of `billingAddress` or
    `billingContact` keeps its value. A field you send as `null` is cleared. A
    billing contact with every field cleared is removed. We record each change
    in your account's audit log against this API key.

    You change your legal name, ABN, ACN and trading name through support, not
    here. Sending `entityDetails` is refused with 422.

    Args:
        idempotency_key (str | Unset):
        body (PatchAccountBillingDetailsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchAccountBillingDetailsResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
