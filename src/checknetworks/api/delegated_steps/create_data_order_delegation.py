from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_data_order_delegation_body import CreateDataOrderDelegationBody
from ...models.create_data_order_delegation_response_201 import CreateDataOrderDelegationResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    order_id: str,
    *,
    body: CreateDataOrderDelegationBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/orders/{order_id}/delegations".format(order_id=quote(str(order_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateDataOrderDelegationResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateDataOrderDelegationResponse201.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateDataOrderDelegationResponse201 | Error]:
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
    body: CreateDataOrderDelegationBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateDataOrderDelegationResponse201 | Error]:
    """ Hand an Order's Step to a Person

     >**Required Scope(s):** data:update

    Emails a named person a one-use link to do one step of this order, for
    when you cannot do it yourself. The one step is `pickAppointment`.
    Someone at the site picks the technician's install time from the
    carrier's free slots. They also give the name and phone number the
    technician should call. You can offer it on an NBN or Opticomm connect
    with no appointment yet. That includes an order waiting for your
    appointment (`order.appointmentRequired`). Any other order is a `409`.

    The link opens a page on your end-user portal, in your branding. The
    person is first emailed a code there. They then see only the site's
    address and the free install times, and book one once. We put the
    appointment on the order as the portal's Appointment card does. An order
    waiting for its appointment is then sent to the carrier. The link works
    for 7 days. When it is used, you get `delegation.used`.

    You get a `403` with the code `no_end_user_portal_access` when your
    account has no end-user portal. That is when it is turned off, or has no
    domain.

    The `Idempotency-Key` is required. A retry after a timeout answers with
    the first delegation and sends no second email.

    One link is open per step at a time. While one is open (`sent` and not
    expired), another for the same step is a `409`, to any address, and
    sends nothing. Resend the open link, or cancel it and hand the step over
    again.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (CreateDataOrderDelegationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateDataOrderDelegationResponse201 | Error]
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
    body: CreateDataOrderDelegationBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateDataOrderDelegationResponse201 | Error | None:
    """ Hand an Order's Step to a Person

     >**Required Scope(s):** data:update

    Emails a named person a one-use link to do one step of this order, for
    when you cannot do it yourself. The one step is `pickAppointment`.
    Someone at the site picks the technician's install time from the
    carrier's free slots. They also give the name and phone number the
    technician should call. You can offer it on an NBN or Opticomm connect
    with no appointment yet. That includes an order waiting for your
    appointment (`order.appointmentRequired`). Any other order is a `409`.

    The link opens a page on your end-user portal, in your branding. The
    person is first emailed a code there. They then see only the site's
    address and the free install times, and book one once. We put the
    appointment on the order as the portal's Appointment card does. An order
    waiting for its appointment is then sent to the carrier. The link works
    for 7 days. When it is used, you get `delegation.used`.

    You get a `403` with the code `no_end_user_portal_access` when your
    account has no end-user portal. That is when it is turned off, or has no
    domain.

    The `Idempotency-Key` is required. A retry after a timeout answers with
    the first delegation and sends no second email.

    One link is open per step at a time. While one is open (`sent` and not
    expired), another for the same step is a `409`, to any address, and
    sends nothing. Resend the open link, or cancel it and hand the step over
    again.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (CreateDataOrderDelegationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateDataOrderDelegationResponse201 | Error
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
    body: CreateDataOrderDelegationBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateDataOrderDelegationResponse201 | Error]:
    """ Hand an Order's Step to a Person

     >**Required Scope(s):** data:update

    Emails a named person a one-use link to do one step of this order, for
    when you cannot do it yourself. The one step is `pickAppointment`.
    Someone at the site picks the technician's install time from the
    carrier's free slots. They also give the name and phone number the
    technician should call. You can offer it on an NBN or Opticomm connect
    with no appointment yet. That includes an order waiting for your
    appointment (`order.appointmentRequired`). Any other order is a `409`.

    The link opens a page on your end-user portal, in your branding. The
    person is first emailed a code there. They then see only the site's
    address and the free install times, and book one once. We put the
    appointment on the order as the portal's Appointment card does. An order
    waiting for its appointment is then sent to the carrier. The link works
    for 7 days. When it is used, you get `delegation.used`.

    You get a `403` with the code `no_end_user_portal_access` when your
    account has no end-user portal. That is when it is turned off, or has no
    domain.

    The `Idempotency-Key` is required. A retry after a timeout answers with
    the first delegation and sends no second email.

    One link is open per step at a time. While one is open (`sent` and not
    expired), another for the same step is a `409`, to any address, and
    sends nothing. Resend the open link, or cancel it and hand the step over
    again.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (CreateDataOrderDelegationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateDataOrderDelegationResponse201 | Error]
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
    body: CreateDataOrderDelegationBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateDataOrderDelegationResponse201 | Error | None:
    """ Hand an Order's Step to a Person

     >**Required Scope(s):** data:update

    Emails a named person a one-use link to do one step of this order, for
    when you cannot do it yourself. The one step is `pickAppointment`.
    Someone at the site picks the technician's install time from the
    carrier's free slots. They also give the name and phone number the
    technician should call. You can offer it on an NBN or Opticomm connect
    with no appointment yet. That includes an order waiting for your
    appointment (`order.appointmentRequired`). Any other order is a `409`.

    The link opens a page on your end-user portal, in your branding. The
    person is first emailed a code there. They then see only the site's
    address and the free install times, and book one once. We put the
    appointment on the order as the portal's Appointment card does. An order
    waiting for its appointment is then sent to the carrier. The link works
    for 7 days. When it is used, you get `delegation.used`.

    You get a `403` with the code `no_end_user_portal_access` when your
    account has no end-user portal. That is when it is turned off, or has no
    domain.

    The `Idempotency-Key` is required. A retry after a timeout answers with
    the first delegation and sends no second email.

    One link is open per step at a time. While one is open (`sent` and not
    expired), another for the same step is a `409`, to any address, and
    sends nothing. Resend the open link, or cancel it and hand the step over
    again.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (CreateDataOrderDelegationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateDataOrderDelegationResponse201 | Error
     """


    return (await asyncio_detailed(
        order_id=order_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
