from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_order_timeslots_response_200 import GetDataOrderTimeslotsResponse200
from typing import cast



def _get_kwargs(
    order_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/orders/{order_id}/timeslots".format(order_id=quote(str(order_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataOrderTimeslotsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataOrderTimeslotsResponse200.from_dict(response.json())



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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataOrderTimeslotsResponse200]:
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

) -> Response[Error | GetDataOrderTimeslotsResponse200]:
    """ Timeslots for a Waiting Order

     Returns the technician timeslots for an order waiting for an appointment.
    We read them live from the order's network, for the appointment type the
    order needs. The read starts at the order's `preferredAppointmentDate`,
    or today. On Opticomm it looks two weeks ahead.

    Reserve a slot on the network's appointment endpoint (/nbn/appointments
    or /opticomm/appointments). Then attach it with PATCH
    /data/orders/{orderId}. `timeslots` is that network's own timeslot
    document, as its appointment search returns it.

    Args:
        order_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataOrderTimeslotsResponse200]
     """


    kwargs = _get_kwargs(
        order_id=order_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    order_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetDataOrderTimeslotsResponse200 | None:
    """ Timeslots for a Waiting Order

     Returns the technician timeslots for an order waiting for an appointment.
    We read them live from the order's network, for the appointment type the
    order needs. The read starts at the order's `preferredAppointmentDate`,
    or today. On Opticomm it looks two weeks ahead.

    Reserve a slot on the network's appointment endpoint (/nbn/appointments
    or /opticomm/appointments). Then attach it with PATCH
    /data/orders/{orderId}. `timeslots` is that network's own timeslot
    document, as its appointment search returns it.

    Args:
        order_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataOrderTimeslotsResponse200
     """


    return sync_detailed(
        order_id=order_id,
client=client,

    ).parsed

async def asyncio_detailed(
    order_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDataOrderTimeslotsResponse200]:
    """ Timeslots for a Waiting Order

     Returns the technician timeslots for an order waiting for an appointment.
    We read them live from the order's network, for the appointment type the
    order needs. The read starts at the order's `preferredAppointmentDate`,
    or today. On Opticomm it looks two weeks ahead.

    Reserve a slot on the network's appointment endpoint (/nbn/appointments
    or /opticomm/appointments). Then attach it with PATCH
    /data/orders/{orderId}. `timeslots` is that network's own timeslot
    document, as its appointment search returns it.

    Args:
        order_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataOrderTimeslotsResponse200]
     """


    kwargs = _get_kwargs(
        order_id=order_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    order_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetDataOrderTimeslotsResponse200 | None:
    """ Timeslots for a Waiting Order

     Returns the technician timeslots for an order waiting for an appointment.
    We read them live from the order's network, for the appointment type the
    order needs. The read starts at the order's `preferredAppointmentDate`,
    or today. On Opticomm it looks two weeks ahead.

    Reserve a slot on the network's appointment endpoint (/nbn/appointments
    or /opticomm/appointments). Then attach it with PATCH
    /data/orders/{orderId}. `timeslots` is that network's own timeslot
    document, as its appointment search returns it.

    Args:
        order_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataOrderTimeslotsResponse200
     """


    return (await asyncio_detailed(
        order_id=order_id,
client=client,

    )).parsed
