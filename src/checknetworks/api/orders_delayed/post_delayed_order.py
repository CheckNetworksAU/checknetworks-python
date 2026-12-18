from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_delayed_order_body import PostDelayedOrderBody
from ...models.post_delayed_order_response_201 import PostDelayedOrderResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PostDelayedOrderBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/nbn/orders/delayed",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostDelayedOrderResponse201 | None:
    if response.status_code == 201:
        response_201 = PostDelayedOrderResponse201.from_dict(response.json())



        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostDelayedOrderResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostDelayedOrderBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDelayedOrderResponse201]:
    """ Create a Delayed Order

     Limit: 30 per minute for the account (carrier write).

    Places an nbn Connect order and holds it until `submitTimestamp`. Nothing
    is sent to the carrier until then.

    The order fields are those of the Product Order for the location's access
    technology (NFAS, NHAS, NCAS or NWAS). Send an NTD (`ntdId`) for fibre,
    HFC and fixed wireless. Send a copper pair (`copperPairId`) for copper.
    Add the options that technology takes. Find the selectable SKUs first with
    the Product Qualification APIs. A Delayed Order takes no transfer, so we
    do not read the transfer fields.

    **An order a technician attends is placed now, not held.** An order that
    needs an install appointment is scheduled by that appointment. That means
    a new NTD, or a copper pair a technician attends. Reserve a slot on the
    day you want with `POST /nbn/appointments/reserve`. Then send its
    `appointmentId`. We check it as the Product Order checks it.

    We then place the order with nbn at once, with that appointment, so the
    slot is locked in. You do not need `submitTimestamp`, and we do not read it.
    The 201 answers `status` `Submitted` with the carrier's `orderId` and the
    `appointmentId`. The order is not held, and it is not listed among your
    Delayed Orders. You can schedule it as far ahead as nbn offers
    appointments.

    To change its day, move the appointment with
    `PATCH /nbn/appointments/appointment/{appointmentId}/reschedule`. The
    reschedule route here answers 409 `placed_with_appointment`.

    To cancel it, send `DELETE /nbn/orders/delayed/{delayedOrderRef}`. It
    withdraws the order with nbn and answers 204. If nbn refuses (the order
    is past its point of no return) or can't be reached, it answers 202, and
    our team settles it with nbn and lets you know.

    Without an `appointmentId`, such an order is refused with a 422. The
    violation is `appointment_required` on `appointmentId`, and its message
    says to reserve an appointment and send it.

    **A Fibre Uplift** is scheduled the same way. Send these:

    - `fibreUplift` `true`.
    - An uplift plan: a `bandwidthProductSku` ending `-UPL`.
    - The `appointmentId` of a slot reserved with `alternativeTechnology`
      `Fibre`.

    Do not send `ntdId`, `unidPortId` or `copperPairId`. nbn installs a new
    NTD, of the `ntdType` you send, if any. We place it as an NFAS order at once, where the location's
    qualification says `upliftAvailable` and nbn's own uplift qualification,
    read again then, still offers it. Otherwise it is a 422. Any other plan on
    an uplift, or an uplift plan on any other order, is a 422 too. A 12-month
    term applies.

    The order records the location's own access technology. We read it from
    the location's qualification when the order is held, as a Connect does. A
    location with no technology that can be ordered is a 422. A qualification
    that cannot be read is a 502.

    We build and check the order for that technology as its Product Order is
    checked, when it is held. HFC uses port 1. Copper takes the pair and its
    options. We refuse an order the Product Order would refuse with the same
    422 and its `violations`. That includes an NTD or pair the location does
    not have, an installation workforce or delivery details the location's
    Service Class does not allow, and a phone service on a pair that has none.

    Whether a UNI-D port is free, and whether the location still offers the
    bandwidth and SLA, are checked when we send the order, as they can change
    before then.

    The order takes the end user and the add-ons as `POST /data/orders` does.
    If you leave `addons` out, we attach the plan's default add-ons. A list
    attaches exactly that list. An empty list attaches none. Add-ons start
    billing when the carrier accepts the order, once it is sent.

    You can reschedule a Delayed Order, submit it immediately, or cancel it at
    no cost, any time before submission.

    A location that already has an open order on your account is refused with
    a 409. An open order is draft, delayed, submitted or in progress. A hold
    never makes a second order for the same premises. We run the check again
    at the submit time. A clash then holds the order for you (see
    `order.delayed`).

    Args:
        idempotency_key (str | Unset):
        body (PostDelayedOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDelayedOrderResponse201]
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
    body: PostDelayedOrderBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDelayedOrderResponse201 | None:
    """ Create a Delayed Order

     Limit: 30 per minute for the account (carrier write).

    Places an nbn Connect order and holds it until `submitTimestamp`. Nothing
    is sent to the carrier until then.

    The order fields are those of the Product Order for the location's access
    technology (NFAS, NHAS, NCAS or NWAS). Send an NTD (`ntdId`) for fibre,
    HFC and fixed wireless. Send a copper pair (`copperPairId`) for copper.
    Add the options that technology takes. Find the selectable SKUs first with
    the Product Qualification APIs. A Delayed Order takes no transfer, so we
    do not read the transfer fields.

    **An order a technician attends is placed now, not held.** An order that
    needs an install appointment is scheduled by that appointment. That means
    a new NTD, or a copper pair a technician attends. Reserve a slot on the
    day you want with `POST /nbn/appointments/reserve`. Then send its
    `appointmentId`. We check it as the Product Order checks it.

    We then place the order with nbn at once, with that appointment, so the
    slot is locked in. You do not need `submitTimestamp`, and we do not read it.
    The 201 answers `status` `Submitted` with the carrier's `orderId` and the
    `appointmentId`. The order is not held, and it is not listed among your
    Delayed Orders. You can schedule it as far ahead as nbn offers
    appointments.

    To change its day, move the appointment with
    `PATCH /nbn/appointments/appointment/{appointmentId}/reschedule`. The
    reschedule route here answers 409 `placed_with_appointment`.

    To cancel it, send `DELETE /nbn/orders/delayed/{delayedOrderRef}`. It
    withdraws the order with nbn and answers 204. If nbn refuses (the order
    is past its point of no return) or can't be reached, it answers 202, and
    our team settles it with nbn and lets you know.

    Without an `appointmentId`, such an order is refused with a 422. The
    violation is `appointment_required` on `appointmentId`, and its message
    says to reserve an appointment and send it.

    **A Fibre Uplift** is scheduled the same way. Send these:

    - `fibreUplift` `true`.
    - An uplift plan: a `bandwidthProductSku` ending `-UPL`.
    - The `appointmentId` of a slot reserved with `alternativeTechnology`
      `Fibre`.

    Do not send `ntdId`, `unidPortId` or `copperPairId`. nbn installs a new
    NTD, of the `ntdType` you send, if any. We place it as an NFAS order at once, where the location's
    qualification says `upliftAvailable` and nbn's own uplift qualification,
    read again then, still offers it. Otherwise it is a 422. Any other plan on
    an uplift, or an uplift plan on any other order, is a 422 too. A 12-month
    term applies.

    The order records the location's own access technology. We read it from
    the location's qualification when the order is held, as a Connect does. A
    location with no technology that can be ordered is a 422. A qualification
    that cannot be read is a 502.

    We build and check the order for that technology as its Product Order is
    checked, when it is held. HFC uses port 1. Copper takes the pair and its
    options. We refuse an order the Product Order would refuse with the same
    422 and its `violations`. That includes an NTD or pair the location does
    not have, an installation workforce or delivery details the location's
    Service Class does not allow, and a phone service on a pair that has none.

    Whether a UNI-D port is free, and whether the location still offers the
    bandwidth and SLA, are checked when we send the order, as they can change
    before then.

    The order takes the end user and the add-ons as `POST /data/orders` does.
    If you leave `addons` out, we attach the plan's default add-ons. A list
    attaches exactly that list. An empty list attaches none. Add-ons start
    billing when the carrier accepts the order, once it is sent.

    You can reschedule a Delayed Order, submit it immediately, or cancel it at
    no cost, any time before submission.

    A location that already has an open order on your account is refused with
    a 409. An open order is draft, delayed, submitted or in progress. A hold
    never makes a second order for the same premises. We run the check again
    at the submit time. A clash then holds the order for you (see
    `order.delayed`).

    Args:
        idempotency_key (str | Unset):
        body (PostDelayedOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDelayedOrderResponse201
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostDelayedOrderBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDelayedOrderResponse201]:
    """ Create a Delayed Order

     Limit: 30 per minute for the account (carrier write).

    Places an nbn Connect order and holds it until `submitTimestamp`. Nothing
    is sent to the carrier until then.

    The order fields are those of the Product Order for the location's access
    technology (NFAS, NHAS, NCAS or NWAS). Send an NTD (`ntdId`) for fibre,
    HFC and fixed wireless. Send a copper pair (`copperPairId`) for copper.
    Add the options that technology takes. Find the selectable SKUs first with
    the Product Qualification APIs. A Delayed Order takes no transfer, so we
    do not read the transfer fields.

    **An order a technician attends is placed now, not held.** An order that
    needs an install appointment is scheduled by that appointment. That means
    a new NTD, or a copper pair a technician attends. Reserve a slot on the
    day you want with `POST /nbn/appointments/reserve`. Then send its
    `appointmentId`. We check it as the Product Order checks it.

    We then place the order with nbn at once, with that appointment, so the
    slot is locked in. You do not need `submitTimestamp`, and we do not read it.
    The 201 answers `status` `Submitted` with the carrier's `orderId` and the
    `appointmentId`. The order is not held, and it is not listed among your
    Delayed Orders. You can schedule it as far ahead as nbn offers
    appointments.

    To change its day, move the appointment with
    `PATCH /nbn/appointments/appointment/{appointmentId}/reschedule`. The
    reschedule route here answers 409 `placed_with_appointment`.

    To cancel it, send `DELETE /nbn/orders/delayed/{delayedOrderRef}`. It
    withdraws the order with nbn and answers 204. If nbn refuses (the order
    is past its point of no return) or can't be reached, it answers 202, and
    our team settles it with nbn and lets you know.

    Without an `appointmentId`, such an order is refused with a 422. The
    violation is `appointment_required` on `appointmentId`, and its message
    says to reserve an appointment and send it.

    **A Fibre Uplift** is scheduled the same way. Send these:

    - `fibreUplift` `true`.
    - An uplift plan: a `bandwidthProductSku` ending `-UPL`.
    - The `appointmentId` of a slot reserved with `alternativeTechnology`
      `Fibre`.

    Do not send `ntdId`, `unidPortId` or `copperPairId`. nbn installs a new
    NTD, of the `ntdType` you send, if any. We place it as an NFAS order at once, where the location's
    qualification says `upliftAvailable` and nbn's own uplift qualification,
    read again then, still offers it. Otherwise it is a 422. Any other plan on
    an uplift, or an uplift plan on any other order, is a 422 too. A 12-month
    term applies.

    The order records the location's own access technology. We read it from
    the location's qualification when the order is held, as a Connect does. A
    location with no technology that can be ordered is a 422. A qualification
    that cannot be read is a 502.

    We build and check the order for that technology as its Product Order is
    checked, when it is held. HFC uses port 1. Copper takes the pair and its
    options. We refuse an order the Product Order would refuse with the same
    422 and its `violations`. That includes an NTD or pair the location does
    not have, an installation workforce or delivery details the location's
    Service Class does not allow, and a phone service on a pair that has none.

    Whether a UNI-D port is free, and whether the location still offers the
    bandwidth and SLA, are checked when we send the order, as they can change
    before then.

    The order takes the end user and the add-ons as `POST /data/orders` does.
    If you leave `addons` out, we attach the plan's default add-ons. A list
    attaches exactly that list. An empty list attaches none. Add-ons start
    billing when the carrier accepts the order, once it is sent.

    You can reschedule a Delayed Order, submit it immediately, or cancel it at
    no cost, any time before submission.

    A location that already has an open order on your account is refused with
    a 409. An open order is draft, delayed, submitted or in progress. A hold
    never makes a second order for the same premises. We run the check again
    at the submit time. A clash then holds the order for you (see
    `order.delayed`).

    Args:
        idempotency_key (str | Unset):
        body (PostDelayedOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDelayedOrderResponse201]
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
    body: PostDelayedOrderBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDelayedOrderResponse201 | None:
    """ Create a Delayed Order

     Limit: 30 per minute for the account (carrier write).

    Places an nbn Connect order and holds it until `submitTimestamp`. Nothing
    is sent to the carrier until then.

    The order fields are those of the Product Order for the location's access
    technology (NFAS, NHAS, NCAS or NWAS). Send an NTD (`ntdId`) for fibre,
    HFC and fixed wireless. Send a copper pair (`copperPairId`) for copper.
    Add the options that technology takes. Find the selectable SKUs first with
    the Product Qualification APIs. A Delayed Order takes no transfer, so we
    do not read the transfer fields.

    **An order a technician attends is placed now, not held.** An order that
    needs an install appointment is scheduled by that appointment. That means
    a new NTD, or a copper pair a technician attends. Reserve a slot on the
    day you want with `POST /nbn/appointments/reserve`. Then send its
    `appointmentId`. We check it as the Product Order checks it.

    We then place the order with nbn at once, with that appointment, so the
    slot is locked in. You do not need `submitTimestamp`, and we do not read it.
    The 201 answers `status` `Submitted` with the carrier's `orderId` and the
    `appointmentId`. The order is not held, and it is not listed among your
    Delayed Orders. You can schedule it as far ahead as nbn offers
    appointments.

    To change its day, move the appointment with
    `PATCH /nbn/appointments/appointment/{appointmentId}/reschedule`. The
    reschedule route here answers 409 `placed_with_appointment`.

    To cancel it, send `DELETE /nbn/orders/delayed/{delayedOrderRef}`. It
    withdraws the order with nbn and answers 204. If nbn refuses (the order
    is past its point of no return) or can't be reached, it answers 202, and
    our team settles it with nbn and lets you know.

    Without an `appointmentId`, such an order is refused with a 422. The
    violation is `appointment_required` on `appointmentId`, and its message
    says to reserve an appointment and send it.

    **A Fibre Uplift** is scheduled the same way. Send these:

    - `fibreUplift` `true`.
    - An uplift plan: a `bandwidthProductSku` ending `-UPL`.
    - The `appointmentId` of a slot reserved with `alternativeTechnology`
      `Fibre`.

    Do not send `ntdId`, `unidPortId` or `copperPairId`. nbn installs a new
    NTD, of the `ntdType` you send, if any. We place it as an NFAS order at once, where the location's
    qualification says `upliftAvailable` and nbn's own uplift qualification,
    read again then, still offers it. Otherwise it is a 422. Any other plan on
    an uplift, or an uplift plan on any other order, is a 422 too. A 12-month
    term applies.

    The order records the location's own access technology. We read it from
    the location's qualification when the order is held, as a Connect does. A
    location with no technology that can be ordered is a 422. A qualification
    that cannot be read is a 502.

    We build and check the order for that technology as its Product Order is
    checked, when it is held. HFC uses port 1. Copper takes the pair and its
    options. We refuse an order the Product Order would refuse with the same
    422 and its `violations`. That includes an NTD or pair the location does
    not have, an installation workforce or delivery details the location's
    Service Class does not allow, and a phone service on a pair that has none.

    Whether a UNI-D port is free, and whether the location still offers the
    bandwidth and SLA, are checked when we send the order, as they can change
    before then.

    The order takes the end user and the add-ons as `POST /data/orders` does.
    If you leave `addons` out, we attach the plan's default add-ons. A list
    attaches exactly that list. An empty list attaches none. Add-ons start
    billing when the carrier accepts the order, once it is sent.

    You can reschedule a Delayed Order, submit it immediately, or cancel it at
    no cost, any time before submission.

    A location that already has an open order on your account is refused with
    a 409. An open order is draft, delayed, submitted or in progress. A hold
    never makes a second order for the same premises. We run the check again
    at the submit time. A clash then holds the order for you (see
    `order.delayed`).

    Args:
        idempotency_key (str | Unset):
        body (PostDelayedOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDelayedOrderResponse201
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
