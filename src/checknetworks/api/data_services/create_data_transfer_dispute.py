from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_data_transfer_dispute_body import CreateDataTransferDisputeBody
from ...models.create_data_transfer_dispute_response_201 import CreateDataTransferDisputeResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateDataTransferDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/transfer-disputes",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateDataTransferDisputeResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateDataTransferDisputeResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateDataTransferDisputeResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateDataTransferDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateDataTransferDisputeResponse201 | Error]:
    """ Dispute a transfer

     >**Required Scope(s):** data:create

    Disputes the transfer of one of your services to another provider,
    because your end user did not authorise it. We pass it to that provider.
    They have two business days from when they receive it to reject it, or
    the transfer is deemed invalid. We email your account their answer.

    You can dispute a transfer within 20 business days of its completing. A
    service you did not lose to a transfer in that time, or whose transfer is
    already disputed, is a `422`.

    Args:
        idempotency_key (str | Unset):
        body (CreateDataTransferDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateDataTransferDisputeResponse201 | Error]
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
    body: CreateDataTransferDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateDataTransferDisputeResponse201 | Error | None:
    """ Dispute a transfer

     >**Required Scope(s):** data:create

    Disputes the transfer of one of your services to another provider,
    because your end user did not authorise it. We pass it to that provider.
    They have two business days from when they receive it to reject it, or
    the transfer is deemed invalid. We email your account their answer.

    You can dispute a transfer within 20 business days of its completing. A
    service you did not lose to a transfer in that time, or whose transfer is
    already disputed, is a `422`.

    Args:
        idempotency_key (str | Unset):
        body (CreateDataTransferDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateDataTransferDisputeResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateDataTransferDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateDataTransferDisputeResponse201 | Error]:
    """ Dispute a transfer

     >**Required Scope(s):** data:create

    Disputes the transfer of one of your services to another provider,
    because your end user did not authorise it. We pass it to that provider.
    They have two business days from when they receive it to reject it, or
    the transfer is deemed invalid. We email your account their answer.

    You can dispute a transfer within 20 business days of its completing. A
    service you did not lose to a transfer in that time, or whose transfer is
    already disputed, is a `422`.

    Args:
        idempotency_key (str | Unset):
        body (CreateDataTransferDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateDataTransferDisputeResponse201 | Error]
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
    body: CreateDataTransferDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateDataTransferDisputeResponse201 | Error | None:
    """ Dispute a transfer

     >**Required Scope(s):** data:create

    Disputes the transfer of one of your services to another provider,
    because your end user did not authorise it. We pass it to that provider.
    They have two business days from when they receive it to reject it, or
    the transfer is deemed invalid. We email your account their answer.

    You can dispute a transfer within 20 business days of its completing. A
    service you did not lose to a transfer in that time, or whose transfer is
    already disputed, is a `422`.

    Args:
        idempotency_key (str | Unset):
        body (CreateDataTransferDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateDataTransferDisputeResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
