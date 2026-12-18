from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_outage_subscription_body import PostOutageSubscriptionBody
from ...models.post_outage_subscription_response_202 import PostOutageSubscriptionResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PostOutageSubscriptionBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/outages/subscriptions",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostOutageSubscriptionResponse202 | None:
    if response.status_code == 202:
        response_202 = PostOutageSubscriptionResponse202.from_dict(response.json())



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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostOutageSubscriptionResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostOutageSubscriptionBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostOutageSubscriptionResponse202]:
    """ Subscribe an Address to Outage Notices

     >**Required Scope(s):** account:update

    Subscribes a team mailbox or an on-call mobile to our outage notices, as
    the sign-up on the public status page does. We send the person a link to
    confirm, by email or by text. The subscription stays `pending` until
    they follow it, and notices start only then.

    Ask again for a pending address and we send a new link once 5 minutes
    have passed since the last one. We send a mobile at most 3 links. After
    that, subscribe it by email.

    The subscription is your account's own, with its own confirmation. If an
    address is also signed up on the public status page, or by another
    account, it is confirmed again for your list and theirs is left as it
    is. Someone on more than one list is sent each notice once.

    Stop yours with `DELETE /outages/subscriptions/{id}`. That leaves the
    address's other lists as they are.

    The unsubscribe link in a notice is the person's own choice. It stops
    every status notice to the address, on the public list, yours and every
    other account's. Their subscription then leaves
    `GET /outages/subscriptions`, as one you removed does.

    Args:
        idempotency_key (str | Unset):
        body (PostOutageSubscriptionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostOutageSubscriptionResponse202]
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
    body: PostOutageSubscriptionBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostOutageSubscriptionResponse202 | None:
    """ Subscribe an Address to Outage Notices

     >**Required Scope(s):** account:update

    Subscribes a team mailbox or an on-call mobile to our outage notices, as
    the sign-up on the public status page does. We send the person a link to
    confirm, by email or by text. The subscription stays `pending` until
    they follow it, and notices start only then.

    Ask again for a pending address and we send a new link once 5 minutes
    have passed since the last one. We send a mobile at most 3 links. After
    that, subscribe it by email.

    The subscription is your account's own, with its own confirmation. If an
    address is also signed up on the public status page, or by another
    account, it is confirmed again for your list and theirs is left as it
    is. Someone on more than one list is sent each notice once.

    Stop yours with `DELETE /outages/subscriptions/{id}`. That leaves the
    address's other lists as they are.

    The unsubscribe link in a notice is the person's own choice. It stops
    every status notice to the address, on the public list, yours and every
    other account's. Their subscription then leaves
    `GET /outages/subscriptions`, as one you removed does.

    Args:
        idempotency_key (str | Unset):
        body (PostOutageSubscriptionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostOutageSubscriptionResponse202
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostOutageSubscriptionBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostOutageSubscriptionResponse202]:
    """ Subscribe an Address to Outage Notices

     >**Required Scope(s):** account:update

    Subscribes a team mailbox or an on-call mobile to our outage notices, as
    the sign-up on the public status page does. We send the person a link to
    confirm, by email or by text. The subscription stays `pending` until
    they follow it, and notices start only then.

    Ask again for a pending address and we send a new link once 5 minutes
    have passed since the last one. We send a mobile at most 3 links. After
    that, subscribe it by email.

    The subscription is your account's own, with its own confirmation. If an
    address is also signed up on the public status page, or by another
    account, it is confirmed again for your list and theirs is left as it
    is. Someone on more than one list is sent each notice once.

    Stop yours with `DELETE /outages/subscriptions/{id}`. That leaves the
    address's other lists as they are.

    The unsubscribe link in a notice is the person's own choice. It stops
    every status notice to the address, on the public list, yours and every
    other account's. Their subscription then leaves
    `GET /outages/subscriptions`, as one you removed does.

    Args:
        idempotency_key (str | Unset):
        body (PostOutageSubscriptionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostOutageSubscriptionResponse202]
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
    body: PostOutageSubscriptionBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostOutageSubscriptionResponse202 | None:
    """ Subscribe an Address to Outage Notices

     >**Required Scope(s):** account:update

    Subscribes a team mailbox or an on-call mobile to our outage notices, as
    the sign-up on the public status page does. We send the person a link to
    confirm, by email or by text. The subscription stays `pending` until
    they follow it, and notices start only then.

    Ask again for a pending address and we send a new link once 5 minutes
    have passed since the last one. We send a mobile at most 3 links. After
    that, subscribe it by email.

    The subscription is your account's own, with its own confirmation. If an
    address is also signed up on the public status page, or by another
    account, it is confirmed again for your list and theirs is left as it
    is. Someone on more than one list is sent each notice once.

    Stop yours with `DELETE /outages/subscriptions/{id}`. That leaves the
    address's other lists as they are.

    The unsubscribe link in a notice is the person's own choice. It stops
    every status notice to the address, on the public list, yours and every
    other account's. Their subscription then leaves
    `GET /outages/subscriptions`, as one you removed does.

    Args:
        idempotency_key (str | Unset):
        body (PostOutageSubscriptionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostOutageSubscriptionResponse202
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
