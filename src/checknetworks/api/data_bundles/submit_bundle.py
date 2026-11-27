from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.submit_bundle_body import SubmitBundleBody
from ...models.submit_bundle_response_202 import SubmitBundleResponse202
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: SubmitBundleBody | Unset = UNSET,
    idempotency_key: str,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/bundles/{id}/submit".format(id=quote(str(id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | SubmitBundleResponse202 | None:
    if response.status_code == 202:
        response_202 = SubmitBundleResponse202.from_dict(response.json())



        return response_202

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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | SubmitBundleResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: SubmitBundleBody | Unset = UNSET,
    idempotency_key: str,

) -> Response[Error | SubmitBundleResponse202]:
    """ Submit a bundle

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Submit the bundle, as the portal's Submit All: every item that is ready
    is sent now, each on its own, and the items that wait are sent as the
    items above them complete. Read the bundle to follow each item. Sent
    again, it sends anything added or made ready since.

    To check out only some of the draft data orders, list their ids in
    `orders`, as the portal's ticked rows. Only those are checked out; every
    other draft stays in the bundle as a draft, to check out later, change or
    remove. Without `orders`, every draft that is ready is checked out.

    Each draft the submit was for is answered in `orders`: `submitted`
    (`scheduled` with `sendAt`), or `refused` with the
    `checkoutBlockedReason` its item shows on the bundle read and the words
    for it. One refusal does not stop the rest, and a refused draft stays a
    draft in the bundle. A draft whose price has gone up since it was added
    is refused with `price_changed` and its `price` today: accept it with
    `acceptNewPrice` on `PATCH /bundles/{id}/items/{itemId}`, and submit
    again. An id in `orders` that is not a data order in this bundle is a
    `422` on that place in the list, and nothing is sent.

    A bundle with nothing ready to send, or one that has finished, is a
    `409`. Its data orders go to the carrier, so the `Idempotency-Key` is
    required and the call counts against the write limit.

    On a prepaid account, the chosen ready data orders' up-front cost together
    (each one's setup and first charge, ex GST) must fit your balance less
    what orders already sent hold. If it does not, the call is a `422` and
    nothing is sent: the `reason` names the total, the shortfall and what is
    held.

    To send the bundle later instead, give `sendAt`: at least 15 minutes
    and at most 30 days away. The whole bundle waits for that time: each
    draft is held for it, and its number orders and trunk wait with them,
    so nothing goes to a carrier and nothing is provisioned until then.
    `released` is empty (but for the drafts placed now, below), the waiting items are in `waiting`, and
    the
    bundle's `sendAt` is the time. The prepay check is made once, now, for
    the whole checkout. At the time the drafts go, each checked again as a
    delayed order is, then the numbers and trunk as an immediate submit
    would have released them; one that fails is held for a person with the
    reason, and the rest still go. Change the time for all of them with
    `PATCH /bundles/{id}/send-time`, or cancel it with
    `DELETE /bundles/{id}/send-time`, which returns the bundle to how it was
    before the submit. A time outside the window is a `422` on `sendAt`.

    An nbn draft a technician attends (a new NTD, a Fibre Uplift, or no NTD
    chosen) is not held for `sendAt`: its day is its install appointment, so
    it is placed with nbn now with the appointment booked on it, which locks
    the slot in, as `POST /nbn/orders/delayed` places one. It is answered
    `placed` in `orders` and listed in `released`; the rest are held. If such
    a draft has no appointment booked, the call is a `422` naming the drafts
    that need one, and nothing is held or placed: book the appointments and
    submit again. The bundle's send time changes and cancels only the drafts
    it holds. A placed order is with nbn: move its appointment to change its
    day, and cancelling it asks our team, who withdraw it with nbn by hand.

    Args:
        id (UUID):
        idempotency_key (str):
        body (SubmitBundleBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SubmitBundleResponse202]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: SubmitBundleBody | Unset = UNSET,
    idempotency_key: str,

) -> Error | SubmitBundleResponse202 | None:
    """ Submit a bundle

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Submit the bundle, as the portal's Submit All: every item that is ready
    is sent now, each on its own, and the items that wait are sent as the
    items above them complete. Read the bundle to follow each item. Sent
    again, it sends anything added or made ready since.

    To check out only some of the draft data orders, list their ids in
    `orders`, as the portal's ticked rows. Only those are checked out; every
    other draft stays in the bundle as a draft, to check out later, change or
    remove. Without `orders`, every draft that is ready is checked out.

    Each draft the submit was for is answered in `orders`: `submitted`
    (`scheduled` with `sendAt`), or `refused` with the
    `checkoutBlockedReason` its item shows on the bundle read and the words
    for it. One refusal does not stop the rest, and a refused draft stays a
    draft in the bundle. A draft whose price has gone up since it was added
    is refused with `price_changed` and its `price` today: accept it with
    `acceptNewPrice` on `PATCH /bundles/{id}/items/{itemId}`, and submit
    again. An id in `orders` that is not a data order in this bundle is a
    `422` on that place in the list, and nothing is sent.

    A bundle with nothing ready to send, or one that has finished, is a
    `409`. Its data orders go to the carrier, so the `Idempotency-Key` is
    required and the call counts against the write limit.

    On a prepaid account, the chosen ready data orders' up-front cost together
    (each one's setup and first charge, ex GST) must fit your balance less
    what orders already sent hold. If it does not, the call is a `422` and
    nothing is sent: the `reason` names the total, the shortfall and what is
    held.

    To send the bundle later instead, give `sendAt`: at least 15 minutes
    and at most 30 days away. The whole bundle waits for that time: each
    draft is held for it, and its number orders and trunk wait with them,
    so nothing goes to a carrier and nothing is provisioned until then.
    `released` is empty (but for the drafts placed now, below), the waiting items are in `waiting`, and
    the
    bundle's `sendAt` is the time. The prepay check is made once, now, for
    the whole checkout. At the time the drafts go, each checked again as a
    delayed order is, then the numbers and trunk as an immediate submit
    would have released them; one that fails is held for a person with the
    reason, and the rest still go. Change the time for all of them with
    `PATCH /bundles/{id}/send-time`, or cancel it with
    `DELETE /bundles/{id}/send-time`, which returns the bundle to how it was
    before the submit. A time outside the window is a `422` on `sendAt`.

    An nbn draft a technician attends (a new NTD, a Fibre Uplift, or no NTD
    chosen) is not held for `sendAt`: its day is its install appointment, so
    it is placed with nbn now with the appointment booked on it, which locks
    the slot in, as `POST /nbn/orders/delayed` places one. It is answered
    `placed` in `orders` and listed in `released`; the rest are held. If such
    a draft has no appointment booked, the call is a `422` naming the drafts
    that need one, and nothing is held or placed: book the appointments and
    submit again. The bundle's send time changes and cancels only the drafts
    it holds. A placed order is with nbn: move its appointment to change its
    day, and cancelling it asks our team, who withdraw it with nbn by hand.

    Args:
        id (UUID):
        idempotency_key (str):
        body (SubmitBundleBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SubmitBundleResponse202
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: SubmitBundleBody | Unset = UNSET,
    idempotency_key: str,

) -> Response[Error | SubmitBundleResponse202]:
    """ Submit a bundle

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Submit the bundle, as the portal's Submit All: every item that is ready
    is sent now, each on its own, and the items that wait are sent as the
    items above them complete. Read the bundle to follow each item. Sent
    again, it sends anything added or made ready since.

    To check out only some of the draft data orders, list their ids in
    `orders`, as the portal's ticked rows. Only those are checked out; every
    other draft stays in the bundle as a draft, to check out later, change or
    remove. Without `orders`, every draft that is ready is checked out.

    Each draft the submit was for is answered in `orders`: `submitted`
    (`scheduled` with `sendAt`), or `refused` with the
    `checkoutBlockedReason` its item shows on the bundle read and the words
    for it. One refusal does not stop the rest, and a refused draft stays a
    draft in the bundle. A draft whose price has gone up since it was added
    is refused with `price_changed` and its `price` today: accept it with
    `acceptNewPrice` on `PATCH /bundles/{id}/items/{itemId}`, and submit
    again. An id in `orders` that is not a data order in this bundle is a
    `422` on that place in the list, and nothing is sent.

    A bundle with nothing ready to send, or one that has finished, is a
    `409`. Its data orders go to the carrier, so the `Idempotency-Key` is
    required and the call counts against the write limit.

    On a prepaid account, the chosen ready data orders' up-front cost together
    (each one's setup and first charge, ex GST) must fit your balance less
    what orders already sent hold. If it does not, the call is a `422` and
    nothing is sent: the `reason` names the total, the shortfall and what is
    held.

    To send the bundle later instead, give `sendAt`: at least 15 minutes
    and at most 30 days away. The whole bundle waits for that time: each
    draft is held for it, and its number orders and trunk wait with them,
    so nothing goes to a carrier and nothing is provisioned until then.
    `released` is empty (but for the drafts placed now, below), the waiting items are in `waiting`, and
    the
    bundle's `sendAt` is the time. The prepay check is made once, now, for
    the whole checkout. At the time the drafts go, each checked again as a
    delayed order is, then the numbers and trunk as an immediate submit
    would have released them; one that fails is held for a person with the
    reason, and the rest still go. Change the time for all of them with
    `PATCH /bundles/{id}/send-time`, or cancel it with
    `DELETE /bundles/{id}/send-time`, which returns the bundle to how it was
    before the submit. A time outside the window is a `422` on `sendAt`.

    An nbn draft a technician attends (a new NTD, a Fibre Uplift, or no NTD
    chosen) is not held for `sendAt`: its day is its install appointment, so
    it is placed with nbn now with the appointment booked on it, which locks
    the slot in, as `POST /nbn/orders/delayed` places one. It is answered
    `placed` in `orders` and listed in `released`; the rest are held. If such
    a draft has no appointment booked, the call is a `422` naming the drafts
    that need one, and nothing is held or placed: book the appointments and
    submit again. The bundle's send time changes and cancels only the drafts
    it holds. A placed order is with nbn: move its appointment to change its
    day, and cancelling it asks our team, who withdraw it with nbn by hand.

    Args:
        id (UUID):
        idempotency_key (str):
        body (SubmitBundleBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SubmitBundleResponse202]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: SubmitBundleBody | Unset = UNSET,
    idempotency_key: str,

) -> Error | SubmitBundleResponse202 | None:
    """ Submit a bundle

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Submit the bundle, as the portal's Submit All: every item that is ready
    is sent now, each on its own, and the items that wait are sent as the
    items above them complete. Read the bundle to follow each item. Sent
    again, it sends anything added or made ready since.

    To check out only some of the draft data orders, list their ids in
    `orders`, as the portal's ticked rows. Only those are checked out; every
    other draft stays in the bundle as a draft, to check out later, change or
    remove. Without `orders`, every draft that is ready is checked out.

    Each draft the submit was for is answered in `orders`: `submitted`
    (`scheduled` with `sendAt`), or `refused` with the
    `checkoutBlockedReason` its item shows on the bundle read and the words
    for it. One refusal does not stop the rest, and a refused draft stays a
    draft in the bundle. A draft whose price has gone up since it was added
    is refused with `price_changed` and its `price` today: accept it with
    `acceptNewPrice` on `PATCH /bundles/{id}/items/{itemId}`, and submit
    again. An id in `orders` that is not a data order in this bundle is a
    `422` on that place in the list, and nothing is sent.

    A bundle with nothing ready to send, or one that has finished, is a
    `409`. Its data orders go to the carrier, so the `Idempotency-Key` is
    required and the call counts against the write limit.

    On a prepaid account, the chosen ready data orders' up-front cost together
    (each one's setup and first charge, ex GST) must fit your balance less
    what orders already sent hold. If it does not, the call is a `422` and
    nothing is sent: the `reason` names the total, the shortfall and what is
    held.

    To send the bundle later instead, give `sendAt`: at least 15 minutes
    and at most 30 days away. The whole bundle waits for that time: each
    draft is held for it, and its number orders and trunk wait with them,
    so nothing goes to a carrier and nothing is provisioned until then.
    `released` is empty (but for the drafts placed now, below), the waiting items are in `waiting`, and
    the
    bundle's `sendAt` is the time. The prepay check is made once, now, for
    the whole checkout. At the time the drafts go, each checked again as a
    delayed order is, then the numbers and trunk as an immediate submit
    would have released them; one that fails is held for a person with the
    reason, and the rest still go. Change the time for all of them with
    `PATCH /bundles/{id}/send-time`, or cancel it with
    `DELETE /bundles/{id}/send-time`, which returns the bundle to how it was
    before the submit. A time outside the window is a `422` on `sendAt`.

    An nbn draft a technician attends (a new NTD, a Fibre Uplift, or no NTD
    chosen) is not held for `sendAt`: its day is its install appointment, so
    it is placed with nbn now with the appointment booked on it, which locks
    the slot in, as `POST /nbn/orders/delayed` places one. It is answered
    `placed` in `orders` and listed in `released`; the rest are held. If such
    a draft has no appointment booked, the call is a `422` naming the drafts
    that need one, and nothing is held or placed: book the appointments and
    submit again. The bundle's send time changes and cancels only the drafts
    it holds. A placed order is with nbn: move its appointment to change its
    day, and cancelling it asks our team, who withdraw it with nbn by hand.

    Args:
        id (UUID):
        idempotency_key (str):
        body (SubmitBundleBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SubmitBundleResponse202
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
