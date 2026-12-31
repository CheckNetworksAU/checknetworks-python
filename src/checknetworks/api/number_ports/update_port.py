from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_port_body import UpdatePortBody
from ...models.update_port_response_200 import UpdatePortResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    reference: str,
    *,
    body: UpdatePortBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/ports/{reference}".format(reference=quote(str(reference), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdatePortResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdatePortResponse200.from_dict(response.json())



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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdatePortResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    reference: str,
    *,
    client: AuthenticatedClient,
    body: UpdatePortBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdatePortResponse200]:
    """ Set a Port's Cutover or Test Time

     >**Required Scope(s):** voice:update

    Send one or more of these, as the port page in the portal sets them.

    **The cutover you would like**, on a fixed-line or inbound port, until
    the cutover is booked: `preferredCutoverOn` for a date, or `cutoverAsap:
    true` for as soon as possible, not both. A date is a business day (not a
    weekend or national public holiday) within 90 days of the request, and
    at least this many business days from today:

    - CAT A: 5.
    - CAT C: 7, and only once the losing carrier has approved the port.
      Before that, `cutoverAsap: false` says you will choose a date then.
    - Inbound: 2.

    The carriers set the real date. A booked port, a mobile port, or a date
    outside these rules is a 422.

    **The test time:** `testFrom` on a scheduled fixed-line or inbound port: when its
    numbers start routing to your trunk on our network, so you can test your
    PBX before the cutover. As the port page in the portal sets it.

    - It can be any time from 48 hours before the cutover up to the cutover
      itself. `null` puts it back to 24 hours before.
    - It is an ISO 8601 time with its offset, or `Z`.
    - Once the numbers route, it can no longer be changed.
    - Billing starts at the cutover, whatever `testFrom` is.
    - If the cutover moves, a `testFrom` outside the new window goes back to
      24 hours before.

    A port with no cutover booked, a mobile port, or a time outside the window
    is a 422. `port.testRoutingStarted` is sent when the numbers start
    routing.

    **A new customer authority:** `authorityOn`, the day the customer
    authorised the port again, on a port whose authority expired before we
    lodged it (`authorityRenewBy` is set). The port then goes on. Sent for any
    other port, it is a 422.

    **Where its calls go**, until the cutover starts: `routeType`,
    `routeTarget`, `trunk` and `emergencyAddressId`, as `POST /ports` takes
    them. Send the whole choice: `trunk` is needed unless `routeType` is
    `disconnected`. An `emergencyAddressId` you leave out stays as it is. A
    residential line that was made in the portal for this port is cancelled
    when you move the port off it, and nothing is charged for it.

    **Where a mobile's texts go**, until the port completes: `smsDelivery`. A
    blank `secret` keeps the one stored.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (UpdatePortBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdatePortResponse200]
     """


    kwargs = _get_kwargs(
        reference=reference,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    reference: str,
    *,
    client: AuthenticatedClient,
    body: UpdatePortBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdatePortResponse200 | None:
    """ Set a Port's Cutover or Test Time

     >**Required Scope(s):** voice:update

    Send one or more of these, as the port page in the portal sets them.

    **The cutover you would like**, on a fixed-line or inbound port, until
    the cutover is booked: `preferredCutoverOn` for a date, or `cutoverAsap:
    true` for as soon as possible, not both. A date is a business day (not a
    weekend or national public holiday) within 90 days of the request, and
    at least this many business days from today:

    - CAT A: 5.
    - CAT C: 7, and only once the losing carrier has approved the port.
      Before that, `cutoverAsap: false` says you will choose a date then.
    - Inbound: 2.

    The carriers set the real date. A booked port, a mobile port, or a date
    outside these rules is a 422.

    **The test time:** `testFrom` on a scheduled fixed-line or inbound port: when its
    numbers start routing to your trunk on our network, so you can test your
    PBX before the cutover. As the port page in the portal sets it.

    - It can be any time from 48 hours before the cutover up to the cutover
      itself. `null` puts it back to 24 hours before.
    - It is an ISO 8601 time with its offset, or `Z`.
    - Once the numbers route, it can no longer be changed.
    - Billing starts at the cutover, whatever `testFrom` is.
    - If the cutover moves, a `testFrom` outside the new window goes back to
      24 hours before.

    A port with no cutover booked, a mobile port, or a time outside the window
    is a 422. `port.testRoutingStarted` is sent when the numbers start
    routing.

    **A new customer authority:** `authorityOn`, the day the customer
    authorised the port again, on a port whose authority expired before we
    lodged it (`authorityRenewBy` is set). The port then goes on. Sent for any
    other port, it is a 422.

    **Where its calls go**, until the cutover starts: `routeType`,
    `routeTarget`, `trunk` and `emergencyAddressId`, as `POST /ports` takes
    them. Send the whole choice: `trunk` is needed unless `routeType` is
    `disconnected`. An `emergencyAddressId` you leave out stays as it is. A
    residential line that was made in the portal for this port is cancelled
    when you move the port off it, and nothing is charged for it.

    **Where a mobile's texts go**, until the port completes: `smsDelivery`. A
    blank `secret` keeps the one stored.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (UpdatePortBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdatePortResponse200
     """


    return sync_detailed(
        reference=reference,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    reference: str,
    *,
    client: AuthenticatedClient,
    body: UpdatePortBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdatePortResponse200]:
    """ Set a Port's Cutover or Test Time

     >**Required Scope(s):** voice:update

    Send one or more of these, as the port page in the portal sets them.

    **The cutover you would like**, on a fixed-line or inbound port, until
    the cutover is booked: `preferredCutoverOn` for a date, or `cutoverAsap:
    true` for as soon as possible, not both. A date is a business day (not a
    weekend or national public holiday) within 90 days of the request, and
    at least this many business days from today:

    - CAT A: 5.
    - CAT C: 7, and only once the losing carrier has approved the port.
      Before that, `cutoverAsap: false` says you will choose a date then.
    - Inbound: 2.

    The carriers set the real date. A booked port, a mobile port, or a date
    outside these rules is a 422.

    **The test time:** `testFrom` on a scheduled fixed-line or inbound port: when its
    numbers start routing to your trunk on our network, so you can test your
    PBX before the cutover. As the port page in the portal sets it.

    - It can be any time from 48 hours before the cutover up to the cutover
      itself. `null` puts it back to 24 hours before.
    - It is an ISO 8601 time with its offset, or `Z`.
    - Once the numbers route, it can no longer be changed.
    - Billing starts at the cutover, whatever `testFrom` is.
    - If the cutover moves, a `testFrom` outside the new window goes back to
      24 hours before.

    A port with no cutover booked, a mobile port, or a time outside the window
    is a 422. `port.testRoutingStarted` is sent when the numbers start
    routing.

    **A new customer authority:** `authorityOn`, the day the customer
    authorised the port again, on a port whose authority expired before we
    lodged it (`authorityRenewBy` is set). The port then goes on. Sent for any
    other port, it is a 422.

    **Where its calls go**, until the cutover starts: `routeType`,
    `routeTarget`, `trunk` and `emergencyAddressId`, as `POST /ports` takes
    them. Send the whole choice: `trunk` is needed unless `routeType` is
    `disconnected`. An `emergencyAddressId` you leave out stays as it is. A
    residential line that was made in the portal for this port is cancelled
    when you move the port off it, and nothing is charged for it.

    **Where a mobile's texts go**, until the port completes: `smsDelivery`. A
    blank `secret` keeps the one stored.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (UpdatePortBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdatePortResponse200]
     """


    kwargs = _get_kwargs(
        reference=reference,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    reference: str,
    *,
    client: AuthenticatedClient,
    body: UpdatePortBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdatePortResponse200 | None:
    """ Set a Port's Cutover or Test Time

     >**Required Scope(s):** voice:update

    Send one or more of these, as the port page in the portal sets them.

    **The cutover you would like**, on a fixed-line or inbound port, until
    the cutover is booked: `preferredCutoverOn` for a date, or `cutoverAsap:
    true` for as soon as possible, not both. A date is a business day (not a
    weekend or national public holiday) within 90 days of the request, and
    at least this many business days from today:

    - CAT A: 5.
    - CAT C: 7, and only once the losing carrier has approved the port.
      Before that, `cutoverAsap: false` says you will choose a date then.
    - Inbound: 2.

    The carriers set the real date. A booked port, a mobile port, or a date
    outside these rules is a 422.

    **The test time:** `testFrom` on a scheduled fixed-line or inbound port: when its
    numbers start routing to your trunk on our network, so you can test your
    PBX before the cutover. As the port page in the portal sets it.

    - It can be any time from 48 hours before the cutover up to the cutover
      itself. `null` puts it back to 24 hours before.
    - It is an ISO 8601 time with its offset, or `Z`.
    - Once the numbers route, it can no longer be changed.
    - Billing starts at the cutover, whatever `testFrom` is.
    - If the cutover moves, a `testFrom` outside the new window goes back to
      24 hours before.

    A port with no cutover booked, a mobile port, or a time outside the window
    is a 422. `port.testRoutingStarted` is sent when the numbers start
    routing.

    **A new customer authority:** `authorityOn`, the day the customer
    authorised the port again, on a port whose authority expired before we
    lodged it (`authorityRenewBy` is set). The port then goes on. Sent for any
    other port, it is a 422.

    **Where its calls go**, until the cutover starts: `routeType`,
    `routeTarget`, `trunk` and `emergencyAddressId`, as `POST /ports` takes
    them. Send the whole choice: `trunk` is needed unless `routeType` is
    `disconnected`. An `emergencyAddressId` you leave out stays as it is. A
    residential line that was made in the portal for this port is cancelled
    when you move the port off it, and nothing is charged for it.

    **Where a mobile's texts go**, until the port completes: `smsDelivery`. A
    blank `secret` keeps the one stored.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (UpdatePortBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdatePortResponse200
     """


    return (await asyncio_detailed(
        reference=reference,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
