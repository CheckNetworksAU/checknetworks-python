from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_invoice_group_services_body import SetInvoiceGroupServicesBody
from ...models.set_invoice_group_services_response_200 import SetInvoiceGroupServicesResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    group_id: UUID,
    *,
    body: SetInvoiceGroupServicesBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/account/invoice-groups/{group_id}/services".format(group_id=quote(str(group_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SetInvoiceGroupServicesResponse200 | None:
    if response.status_code == 200:
        response_200 = SetInvoiceGroupServicesResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SetInvoiceGroupServicesResponse200]:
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
    body: SetInvoiceGroupServicesBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetInvoiceGroupServicesResponse200]:
    """ Set Invoice Group Services

     >**Required Scope(s):** billing:update

    Makes the group's services exactly the list you send. A listed service
    moves in from any other group, because a service is in at most one. A
    service you leave off the list leaves its group and prints under Other.
    An empty list empties the group. A service that is not on your account
    answers `422`. The change applies from the next invoice.

    Args:
        group_id (UUID):
        idempotency_key (str | Unset):
        body (SetInvoiceGroupServicesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetInvoiceGroupServicesResponse200]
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
    body: SetInvoiceGroupServicesBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetInvoiceGroupServicesResponse200 | None:
    """ Set Invoice Group Services

     >**Required Scope(s):** billing:update

    Makes the group's services exactly the list you send. A listed service
    moves in from any other group, because a service is in at most one. A
    service you leave off the list leaves its group and prints under Other.
    An empty list empties the group. A service that is not on your account
    answers `422`. The change applies from the next invoice.

    Args:
        group_id (UUID):
        idempotency_key (str | Unset):
        body (SetInvoiceGroupServicesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetInvoiceGroupServicesResponse200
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
    body: SetInvoiceGroupServicesBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetInvoiceGroupServicesResponse200]:
    """ Set Invoice Group Services

     >**Required Scope(s):** billing:update

    Makes the group's services exactly the list you send. A listed service
    moves in from any other group, because a service is in at most one. A
    service you leave off the list leaves its group and prints under Other.
    An empty list empties the group. A service that is not on your account
    answers `422`. The change applies from the next invoice.

    Args:
        group_id (UUID):
        idempotency_key (str | Unset):
        body (SetInvoiceGroupServicesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetInvoiceGroupServicesResponse200]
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
    body: SetInvoiceGroupServicesBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetInvoiceGroupServicesResponse200 | None:
    """ Set Invoice Group Services

     >**Required Scope(s):** billing:update

    Makes the group's services exactly the list you send. A listed service
    moves in from any other group, because a service is in at most one. A
    service you leave off the list leaves its group and prints under Other.
    An empty list empties the group. A service that is not on your account
    answers `422`. The change applies from the next invoice.

    Args:
        group_id (UUID):
        idempotency_key (str | Unset):
        body (SetInvoiceGroupServicesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetInvoiceGroupServicesResponse200
     """


    return (await asyncio_detailed(
        group_id=group_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
