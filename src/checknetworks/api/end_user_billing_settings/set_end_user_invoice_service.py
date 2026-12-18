from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_end_user_invoice_service_body import SetEndUserInvoiceServiceBody
from ...models.set_end_user_invoice_service_response_200 import SetEndUserInvoiceServiceResponse200
from ...models.set_end_user_invoice_service_service_type import check_set_end_user_invoice_service_service_type
from ...models.set_end_user_invoice_service_service_type import SetEndUserInvoiceServiceServiceType
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    service_type: SetEndUserInvoiceServiceServiceType,
    service_ref: str,
    *,
    body: SetEndUserInvoiceServiceBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/end-users/{end_user}/invoice-services/{service_type}/{service_ref}".format(end_user=quote(str(end_user), safe=""),service_type=quote(str(service_type), safe=""),service_ref=quote(str(service_ref), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SetEndUserInvoiceServiceResponse200 | None:
    if response.status_code == 200:
        response_200 = SetEndUserInvoiceServiceResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SetEndUserInvoiceServiceResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    service_type: SetEndUserInvoiceServiceServiceType,
    service_ref: str,
    *,
    client: AuthenticatedClient,
    body: SetEndUserInvoiceServiceBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetEndUserInvoiceServiceResponse200]:
    """ Set End User Invoice Service Details

     >**Required Scope(s):** retail:update

    Sets the service's own billing label, PO number and cost centre on this
    end user's invoices. Only the fields you send change. Null or blank
    clears one. The change applies from the next invoice.

    Args:
        end_user (str):
        service_type (SetEndUserInvoiceServiceServiceType):
        service_ref (str):
        idempotency_key (str | Unset):
        body (SetEndUserInvoiceServiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetEndUserInvoiceServiceResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
service_type=service_type,
service_ref=service_ref,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    service_type: SetEndUserInvoiceServiceServiceType,
    service_ref: str,
    *,
    client: AuthenticatedClient,
    body: SetEndUserInvoiceServiceBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetEndUserInvoiceServiceResponse200 | None:
    """ Set End User Invoice Service Details

     >**Required Scope(s):** retail:update

    Sets the service's own billing label, PO number and cost centre on this
    end user's invoices. Only the fields you send change. Null or blank
    clears one. The change applies from the next invoice.

    Args:
        end_user (str):
        service_type (SetEndUserInvoiceServiceServiceType):
        service_ref (str):
        idempotency_key (str | Unset):
        body (SetEndUserInvoiceServiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetEndUserInvoiceServiceResponse200
     """


    return sync_detailed(
        end_user=end_user,
service_type=service_type,
service_ref=service_ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    service_type: SetEndUserInvoiceServiceServiceType,
    service_ref: str,
    *,
    client: AuthenticatedClient,
    body: SetEndUserInvoiceServiceBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetEndUserInvoiceServiceResponse200]:
    """ Set End User Invoice Service Details

     >**Required Scope(s):** retail:update

    Sets the service's own billing label, PO number and cost centre on this
    end user's invoices. Only the fields you send change. Null or blank
    clears one. The change applies from the next invoice.

    Args:
        end_user (str):
        service_type (SetEndUserInvoiceServiceServiceType):
        service_ref (str):
        idempotency_key (str | Unset):
        body (SetEndUserInvoiceServiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetEndUserInvoiceServiceResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
service_type=service_type,
service_ref=service_ref,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    service_type: SetEndUserInvoiceServiceServiceType,
    service_ref: str,
    *,
    client: AuthenticatedClient,
    body: SetEndUserInvoiceServiceBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetEndUserInvoiceServiceResponse200 | None:
    """ Set End User Invoice Service Details

     >**Required Scope(s):** retail:update

    Sets the service's own billing label, PO number and cost centre on this
    end user's invoices. Only the fields you send change. Null or blank
    clears one. The change applies from the next invoice.

    Args:
        end_user (str):
        service_type (SetEndUserInvoiceServiceServiceType):
        service_ref (str):
        idempotency_key (str | Unset):
        body (SetEndUserInvoiceServiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetEndUserInvoiceServiceResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
service_type=service_type,
service_ref=service_ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
