from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.data_order_answer import DataOrderAnswer
from ...models.error import Error
from ...models.patch_data_order_response_200 import PatchDataOrderResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    order_id: str,
    *,
    body: DataOrderAnswer,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/data/orders/{order_id}".format(order_id=quote(str(order_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PatchDataOrderResponse200 | None:
    if response.status_code == 200:
        response_200 = PatchDataOrderResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PatchDataOrderResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: DataOrderAnswer,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchDataOrderResponse200]:
    """ Answer a Waiting Order

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Gives an order that is waiting for you what it needs. You see this on the
    order as `actionRequired`, and in the `order.appointmentRequired` or
    `order.ntdFull` webhook. We then place the order with the carrier, and it
    keeps its ID. An order with no provisioning request yet waits for it
    instead, announced as `order.provisioningRequired`. An order waiting
    only for its provisioning request is answered by the provisioning call,
    not here.

    - **Appointment required:** send `appointmentId`, an appointment you
      reserved from the order's timeslots.
    - **NTD full:** send `appointmentId` for a technician to install another
      NTD, or `resourceId` for the port to take over. With `resourceId`, also
      send `serviceId` (the AVC on NBN), `customerAuthorityDate`,
      `transferInformationGiven: true` and `transferAuthority`.

    We check the order again as when it was placed. A mistake comes back as
    a 422 with the reason, and the order keeps waiting.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (DataOrderAnswer): What an order waiting for you needs. That is an appointment, or a
            port to take over. Send `appointmentId` or `resourceId`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchDataOrderResponse200]
     """


    kwargs = _get_kwargs(
        order_id=order_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: DataOrderAnswer,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchDataOrderResponse200 | None:
    """ Answer a Waiting Order

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Gives an order that is waiting for you what it needs. You see this on the
    order as `actionRequired`, and in the `order.appointmentRequired` or
    `order.ntdFull` webhook. We then place the order with the carrier, and it
    keeps its ID. An order with no provisioning request yet waits for it
    instead, announced as `order.provisioningRequired`. An order waiting
    only for its provisioning request is answered by the provisioning call,
    not here.

    - **Appointment required:** send `appointmentId`, an appointment you
      reserved from the order's timeslots.
    - **NTD full:** send `appointmentId` for a technician to install another
      NTD, or `resourceId` for the port to take over. With `resourceId`, also
      send `serviceId` (the AVC on NBN), `customerAuthorityDate`,
      `transferInformationGiven: true` and `transferAuthority`.

    We check the order again as when it was placed. A mistake comes back as
    a 422 with the reason, and the order keeps waiting.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (DataOrderAnswer): What an order waiting for you needs. That is an appointment, or a
            port to take over. Send `appointmentId` or `resourceId`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchDataOrderResponse200
     """


    return sync_detailed(
        order_id=order_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: DataOrderAnswer,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchDataOrderResponse200]:
    """ Answer a Waiting Order

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Gives an order that is waiting for you what it needs. You see this on the
    order as `actionRequired`, and in the `order.appointmentRequired` or
    `order.ntdFull` webhook. We then place the order with the carrier, and it
    keeps its ID. An order with no provisioning request yet waits for it
    instead, announced as `order.provisioningRequired`. An order waiting
    only for its provisioning request is answered by the provisioning call,
    not here.

    - **Appointment required:** send `appointmentId`, an appointment you
      reserved from the order's timeslots.
    - **NTD full:** send `appointmentId` for a technician to install another
      NTD, or `resourceId` for the port to take over. With `resourceId`, also
      send `serviceId` (the AVC on NBN), `customerAuthorityDate`,
      `transferInformationGiven: true` and `transferAuthority`.

    We check the order again as when it was placed. A mistake comes back as
    a 422 with the reason, and the order keeps waiting.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (DataOrderAnswer): What an order waiting for you needs. That is an appointment, or a
            port to take over. Send `appointmentId` or `resourceId`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchDataOrderResponse200]
     """


    kwargs = _get_kwargs(
        order_id=order_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: DataOrderAnswer,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchDataOrderResponse200 | None:
    """ Answer a Waiting Order

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Gives an order that is waiting for you what it needs. You see this on the
    order as `actionRequired`, and in the `order.appointmentRequired` or
    `order.ntdFull` webhook. We then place the order with the carrier, and it
    keeps its ID. An order with no provisioning request yet waits for it
    instead, announced as `order.provisioningRequired`. An order waiting
    only for its provisioning request is answered by the provisioning call,
    not here.

    - **Appointment required:** send `appointmentId`, an appointment you
      reserved from the order's timeslots.
    - **NTD full:** send `appointmentId` for a technician to install another
      NTD, or `resourceId` for the port to take over. With `resourceId`, also
      send `serviceId` (the AVC on NBN), `customerAuthorityDate`,
      `transferInformationGiven: true` and `transferAuthority`.

    We check the order again as when it was placed. A mistake comes back as
    a 422 with the reason, and the order keeps waiting.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (DataOrderAnswer): What an order waiting for you needs. That is an appointment, or a
            port to take over. Send `appointmentId` or `resourceId`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchDataOrderResponse200
     """


    return (await asyncio_detailed(
        order_id=order_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
