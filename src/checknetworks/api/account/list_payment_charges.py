from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_payment_charges_response_200 import ListPaymentChargesResponse200
from ...models.list_payment_charges_status import check_list_payment_charges_status
from ...models.list_payment_charges_status import ListPaymentChargesStatus
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    status: ListPaymentChargesStatus | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["page"] = page

    params["perPage"] = per_page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/payment-charges",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListPaymentChargesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListPaymentChargesResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListPaymentChargesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: ListPaymentChargesStatus | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListPaymentChargesResponse200]:
    """ List Payment Charges

     >**Required Scope(s):** billing:read

    Returns the card and direct debit charges we started on your account,
    newest first. Your system can see a payment under way before it reaches
    your balance. A direct debit stays in flight for a few business days.
    Settled charges appear on List Payments as well.

    Args:
        status (ListPaymentChargesStatus | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPaymentChargesResponse200]
     """


    kwargs = _get_kwargs(
        status=status,
page=page,
per_page=per_page,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    status: ListPaymentChargesStatus | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListPaymentChargesResponse200 | None:
    """ List Payment Charges

     >**Required Scope(s):** billing:read

    Returns the card and direct debit charges we started on your account,
    newest first. Your system can see a payment under way before it reaches
    your balance. A direct debit stays in flight for a few business days.
    Settled charges appear on List Payments as well.

    Args:
        status (ListPaymentChargesStatus | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPaymentChargesResponse200
     """


    return sync_detailed(
        client=client,
status=status,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: ListPaymentChargesStatus | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListPaymentChargesResponse200]:
    """ List Payment Charges

     >**Required Scope(s):** billing:read

    Returns the card and direct debit charges we started on your account,
    newest first. Your system can see a payment under way before it reaches
    your balance. A direct debit stays in flight for a few business days.
    Settled charges appear on List Payments as well.

    Args:
        status (ListPaymentChargesStatus | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPaymentChargesResponse200]
     """


    kwargs = _get_kwargs(
        status=status,
page=page,
per_page=per_page,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    status: ListPaymentChargesStatus | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListPaymentChargesResponse200 | None:
    """ List Payment Charges

     >**Required Scope(s):** billing:read

    Returns the card and direct debit charges we started on your account,
    newest first. Your system can see a payment under way before it reaches
    your balance. A direct debit stays in flight for a few business days.
    Settled charges appear on List Payments as well.

    Args:
        status (ListPaymentChargesStatus | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPaymentChargesResponse200
     """


    return (await asyncio_detailed(
        client=client,
status=status,
page=page,
per_page=per_page,

    )).parsed
