from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.opticomm_appointment import OpticommAppointment
from ...models.opticomm_carrier_error import OpticommCarrierError
from ...models.post_opticomm_appointments_body import PostOpticommAppointmentsBody
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PostOpticommAppointmentsBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/opticomm/appointments",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Error | OpticommCarrierError | list[OpticommAppointment] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = OpticommAppointment.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        def _parse_response_400(data: object) -> Error | OpticommCarrierError:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_400_type_0 = Error.from_dict(data)



                return response_400_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_400_type_1 = OpticommCarrierError.from_dict(data)



            return response_400_type_1

        response_400 = _parse_response_400(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Error | OpticommCarrierError | list[OpticommAppointment]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostOpticommAppointmentsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | Error | OpticommCarrierError | list[OpticommAppointment]]:
    """ Create (Reserve) an Appointment

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Reserves a technician slot. The body is the carrier's own `Appointment`
    create shape. The carrier answers the appointment RESERVED with a sunset
    timer. Attach it to a Connect order before the timer lapses to book it.
    The call answers `200` with the created document in a single-element
    array, as the carrier does.

    `externalId` is your reference, and we hold it on our side. We set
    `accessSeekerContact` ourselves, so a request that sends it is refused.
    `Service Restoration` and `Single Truck Roll` need you to hold a service
    at the property.

    An account may hold at most **5 open install reservations**, unless we
    have set another number for your account. An open install reservation is
    a `Standard Install` or `Additional Install` that is RESERVED, not yet
    attached to an order, with its timer not lapsed. NBN reservations are
    counted separately. The next one answers `409`, whose `reason` gives
    your number. Waiting does not free a place, so attach one to a Connect
    order or cancel it first. Like every carrier write, it needs an
    `Idempotency-Key`.

    Args:
        idempotency_key (str | Unset):
        body (PostOpticommAppointmentsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Error | OpticommCarrierError | list[OpticommAppointment]]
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
    body: PostOpticommAppointmentsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | Error | OpticommCarrierError | list[OpticommAppointment] | None:
    """ Create (Reserve) an Appointment

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Reserves a technician slot. The body is the carrier's own `Appointment`
    create shape. The carrier answers the appointment RESERVED with a sunset
    timer. Attach it to a Connect order before the timer lapses to book it.
    The call answers `200` with the created document in a single-element
    array, as the carrier does.

    `externalId` is your reference, and we hold it on our side. We set
    `accessSeekerContact` ourselves, so a request that sends it is refused.
    `Service Restoration` and `Single Truck Roll` need you to hold a service
    at the property.

    An account may hold at most **5 open install reservations**, unless we
    have set another number for your account. An open install reservation is
    a `Standard Install` or `Additional Install` that is RESERVED, not yet
    attached to an order, with its timer not lapsed. NBN reservations are
    counted separately. The next one answers `409`, whose `reason` gives
    your number. Waiting does not free a place, so attach one to a Connect
    order or cancel it first. Like every carrier write, it needs an
    `Idempotency-Key`.

    Args:
        idempotency_key (str | Unset):
        body (PostOpticommAppointmentsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Error | OpticommCarrierError | list[OpticommAppointment]
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostOpticommAppointmentsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | Error | OpticommCarrierError | list[OpticommAppointment]]:
    """ Create (Reserve) an Appointment

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Reserves a technician slot. The body is the carrier's own `Appointment`
    create shape. The carrier answers the appointment RESERVED with a sunset
    timer. Attach it to a Connect order before the timer lapses to book it.
    The call answers `200` with the created document in a single-element
    array, as the carrier does.

    `externalId` is your reference, and we hold it on our side. We set
    `accessSeekerContact` ourselves, so a request that sends it is refused.
    `Service Restoration` and `Single Truck Roll` need you to hold a service
    at the property.

    An account may hold at most **5 open install reservations**, unless we
    have set another number for your account. An open install reservation is
    a `Standard Install` or `Additional Install` that is RESERVED, not yet
    attached to an order, with its timer not lapsed. NBN reservations are
    counted separately. The next one answers `409`, whose `reason` gives
    your number. Waiting does not free a place, so attach one to a Connect
    order or cancel it first. Like every carrier write, it needs an
    `Idempotency-Key`.

    Args:
        idempotency_key (str | Unset):
        body (PostOpticommAppointmentsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Error | OpticommCarrierError | list[OpticommAppointment]]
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
    body: PostOpticommAppointmentsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | Error | OpticommCarrierError | list[OpticommAppointment] | None:
    """ Create (Reserve) an Appointment

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Reserves a technician slot. The body is the carrier's own `Appointment`
    create shape. The carrier answers the appointment RESERVED with a sunset
    timer. Attach it to a Connect order before the timer lapses to book it.
    The call answers `200` with the created document in a single-element
    array, as the carrier does.

    `externalId` is your reference, and we hold it on our side. We set
    `accessSeekerContact` ourselves, so a request that sends it is refused.
    `Service Restoration` and `Single Truck Roll` need you to hold a service
    at the property.

    An account may hold at most **5 open install reservations**, unless we
    have set another number for your account. An open install reservation is
    a `Standard Install` or `Additional Install` that is RESERVED, not yet
    attached to an order, with its timer not lapsed. NBN reservations are
    counted separately. The next one answers `409`, whose `reason` gives
    your number. Waiting does not free a place, so attach one to a Connect
    order or cancel it first. Like every carrier write, it needs an
    `Idempotency-Key`.

    Args:
        idempotency_key (str | Unset):
        body (PostOpticommAppointmentsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Error | OpticommCarrierError | list[OpticommAppointment]
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
