from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_payment_methods_response_200 import ListPaymentMethodsResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/payment-methods",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListPaymentMethodsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListPaymentMethodsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListPaymentMethodsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | ListPaymentMethodsResponse200]:
    """ List Payment Methods

     >**Required Scope(s):** billing:read

    Returns the cards and direct debit authorities stored on your account, as
    the portal's Payment Methods page lists them. Revoked ones are left out.
    You add a method in the portal only, because it takes your card or bank
    details on the payment provider's own page.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPaymentMethodsResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,

) -> Error | ListPaymentMethodsResponse200 | None:
    """ List Payment Methods

     >**Required Scope(s):** billing:read

    Returns the cards and direct debit authorities stored on your account, as
    the portal's Payment Methods page lists them. Revoked ones are left out.
    You add a method in the portal only, because it takes your card or bank
    details on the payment provider's own page.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPaymentMethodsResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | ListPaymentMethodsResponse200]:
    """ List Payment Methods

     >**Required Scope(s):** billing:read

    Returns the cards and direct debit authorities stored on your account, as
    the portal's Payment Methods page lists them. Revoked ones are left out.
    You add a method in the portal only, because it takes your card or bank
    details on the payment provider's own page.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPaymentMethodsResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,

) -> Error | ListPaymentMethodsResponse200 | None:
    """ List Payment Methods

     >**Required Scope(s):** billing:read

    Returns the cards and direct debit authorities stored on your account, as
    the portal's Payment Methods page lists them. Revoked ones are left out.
    You add a method in the portal only, because it takes your card or bank
    details on the payment provider's own page.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPaymentMethodsResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
