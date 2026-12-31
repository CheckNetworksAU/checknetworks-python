from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.reverse_data_transfer_dispute_body import ReverseDataTransferDisputeBody
from ...models.reverse_data_transfer_dispute_response_200 import ReverseDataTransferDisputeResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    dispute_id: UUID,
    *,
    body: ReverseDataTransferDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/transfer-disputes/{dispute_id}/reversal".format(dispute_id=quote(str(dispute_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ReverseDataTransferDisputeResponse200 | None:
    if response.status_code == 200:
        response_200 = ReverseDataTransferDisputeResponse200.from_dict(response.json())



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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ReverseDataTransferDisputeResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dispute_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ReverseDataTransferDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ReverseDataTransferDisputeResponse200]:
    """ Reverse a disputed transfer

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Orders the service back, on the plan and add-ons it had when it left.
    Follow the order with `GET /data/orders/{orderId}`, using the dispute's
    `reversalOrderId`. The service is billed again from the day it is back,
    with no install or setup fee, and any early termination charge from the
    transfer is taken back.

    The dispute must be `invalid`: the other provider confirmed it, or did
    not reject it in two business days. A transfer can be reversed once, and
    within 20 business days of its completing. Anything else is a `409`. An
    order that could not be sent is a `422`, and you can ask again.

    Like any transfer, it records who authorised it: send
    `transferAuthority`. `transferInformationGiven` is not asked for, because
    a reversal undoes a transfer.

    Args:
        dispute_id (UUID):
        idempotency_key (str | Unset):
        body (ReverseDataTransferDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReverseDataTransferDisputeResponse200]
     """


    kwargs = _get_kwargs(
        dispute_id=dispute_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    dispute_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ReverseDataTransferDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | ReverseDataTransferDisputeResponse200 | None:
    """ Reverse a disputed transfer

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Orders the service back, on the plan and add-ons it had when it left.
    Follow the order with `GET /data/orders/{orderId}`, using the dispute's
    `reversalOrderId`. The service is billed again from the day it is back,
    with no install or setup fee, and any early termination charge from the
    transfer is taken back.

    The dispute must be `invalid`: the other provider confirmed it, or did
    not reject it in two business days. A transfer can be reversed once, and
    within 20 business days of its completing. Anything else is a `409`. An
    order that could not be sent is a `422`, and you can ask again.

    Like any transfer, it records who authorised it: send
    `transferAuthority`. `transferInformationGiven` is not asked for, because
    a reversal undoes a transfer.

    Args:
        dispute_id (UUID):
        idempotency_key (str | Unset):
        body (ReverseDataTransferDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReverseDataTransferDisputeResponse200
     """


    return sync_detailed(
        dispute_id=dispute_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    dispute_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ReverseDataTransferDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ReverseDataTransferDisputeResponse200]:
    """ Reverse a disputed transfer

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Orders the service back, on the plan and add-ons it had when it left.
    Follow the order with `GET /data/orders/{orderId}`, using the dispute's
    `reversalOrderId`. The service is billed again from the day it is back,
    with no install or setup fee, and any early termination charge from the
    transfer is taken back.

    The dispute must be `invalid`: the other provider confirmed it, or did
    not reject it in two business days. A transfer can be reversed once, and
    within 20 business days of its completing. Anything else is a `409`. An
    order that could not be sent is a `422`, and you can ask again.

    Like any transfer, it records who authorised it: send
    `transferAuthority`. `transferInformationGiven` is not asked for, because
    a reversal undoes a transfer.

    Args:
        dispute_id (UUID):
        idempotency_key (str | Unset):
        body (ReverseDataTransferDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReverseDataTransferDisputeResponse200]
     """


    kwargs = _get_kwargs(
        dispute_id=dispute_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    dispute_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ReverseDataTransferDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | ReverseDataTransferDisputeResponse200 | None:
    """ Reverse a disputed transfer

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Orders the service back, on the plan and add-ons it had when it left.
    Follow the order with `GET /data/orders/{orderId}`, using the dispute's
    `reversalOrderId`. The service is billed again from the day it is back,
    with no install or setup fee, and any early termination charge from the
    transfer is taken back.

    The dispute must be `invalid`: the other provider confirmed it, or did
    not reject it in two business days. A transfer can be reversed once, and
    within 20 business days of its completing. Anything else is a `409`. An
    order that could not be sent is a `422`, and you can ask again.

    Like any transfer, it records who authorised it: send
    `transferAuthority`. `transferInformationGiven` is not asked for, because
    a reversal undoes a transfer.

    Args:
        dispute_id (UUID):
        idempotency_key (str | Unset):
        body (ReverseDataTransferDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReverseDataTransferDisputeResponse200
     """


    return (await asyncio_detailed(
        dispute_id=dispute_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
