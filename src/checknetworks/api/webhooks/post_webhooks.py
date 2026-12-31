from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_webhooks_body import PostWebhooksBody
from ...models.post_webhooks_response_201 import PostWebhooksResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PostWebhooksBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/webhooks",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostWebhooksResponse201 | None:
    if response.status_code == 201:
        response_201 = PostWebhooksResponse201.from_dict(response.json())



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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())



        return response_410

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostWebhooksResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostWebhooksBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostWebhooksResponse201]:
    """ Register a Webhook Endpoint

     Registers an HTTPS endpoint to receive event notifications. The
    response includes the endpoint's `secret` **once**. Store it, because
    you cannot read it afterwards. You can rotate it with `PATCH`. The secret
    is the HMAC key for the `X-CN-Signature` body signature on every
    delivery. We never send the secret itself, so check the signature, not a
    header. A retry with the same `Idempotency-Key` returns the secret
    again for 24 hours only, then answers `410`.

    Endpoint URLs must use `https` on port 443 or 8443, carry no username
    or password, and name a host that already resolves to a public address
    when you register it. We refuse a private, loopback or link-local
    address, or a name that does not resolve, with `422`. An account can
    register at most 25 endpoints.

    A URL the account already has answers `409`, and `error.existingWebhookId`
    names the endpoint. Change its events with `PATCH /webhooks/{webhookId}`,
    or get a new secret with `rotateSecret`. We check this before the
    25-endpoint limit.

    An endpoint registered by a key for one brand, or with `brand`, gets only
    the events about that brand. Any other endpoint gets every event.

    A key limited to one end user registers an endpoint for that end user.
    It gets only that end user's SMS and fax events, and their numbers'
    Microsoft Teams link changes. Its `events` may list only `sms.received`,
    `sms.delivered`, `sms.failed`, `fax.received`, `fax.sent`, `fax.failed`
    and `number.teamsLinkChanged`, and any other type, or `*`, is `422`. It
    cannot set `filters`. One end user can register at most 5 endpoints. They
    do not count towards your account's 25, and a URL you already use is free
    for them.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (PostWebhooksBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostWebhooksResponse201]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: PostWebhooksBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostWebhooksResponse201 | None:
    """ Register a Webhook Endpoint

     Registers an HTTPS endpoint to receive event notifications. The
    response includes the endpoint's `secret` **once**. Store it, because
    you cannot read it afterwards. You can rotate it with `PATCH`. The secret
    is the HMAC key for the `X-CN-Signature` body signature on every
    delivery. We never send the secret itself, so check the signature, not a
    header. A retry with the same `Idempotency-Key` returns the secret
    again for 24 hours only, then answers `410`.

    Endpoint URLs must use `https` on port 443 or 8443, carry no username
    or password, and name a host that already resolves to a public address
    when you register it. We refuse a private, loopback or link-local
    address, or a name that does not resolve, with `422`. An account can
    register at most 25 endpoints.

    A URL the account already has answers `409`, and `error.existingWebhookId`
    names the endpoint. Change its events with `PATCH /webhooks/{webhookId}`,
    or get a new secret with `rotateSecret`. We check this before the
    25-endpoint limit.

    An endpoint registered by a key for one brand, or with `brand`, gets only
    the events about that brand. Any other endpoint gets every event.

    A key limited to one end user registers an endpoint for that end user.
    It gets only that end user's SMS and fax events, and their numbers'
    Microsoft Teams link changes. Its `events` may list only `sms.received`,
    `sms.delivered`, `sms.failed`, `fax.received`, `fax.sent`, `fax.failed`
    and `number.teamsLinkChanged`, and any other type, or `*`, is `422`. It
    cannot set `filters`. One end user can register at most 5 endpoints. They
    do not count towards your account's 25, and a URL you already use is free
    for them.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (PostWebhooksBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostWebhooksResponse201
     """


    return sync_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostWebhooksBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostWebhooksResponse201]:
    """ Register a Webhook Endpoint

     Registers an HTTPS endpoint to receive event notifications. The
    response includes the endpoint's `secret` **once**. Store it, because
    you cannot read it afterwards. You can rotate it with `PATCH`. The secret
    is the HMAC key for the `X-CN-Signature` body signature on every
    delivery. We never send the secret itself, so check the signature, not a
    header. A retry with the same `Idempotency-Key` returns the secret
    again for 24 hours only, then answers `410`.

    Endpoint URLs must use `https` on port 443 or 8443, carry no username
    or password, and name a host that already resolves to a public address
    when you register it. We refuse a private, loopback or link-local
    address, or a name that does not resolve, with `422`. An account can
    register at most 25 endpoints.

    A URL the account already has answers `409`, and `error.existingWebhookId`
    names the endpoint. Change its events with `PATCH /webhooks/{webhookId}`,
    or get a new secret with `rotateSecret`. We check this before the
    25-endpoint limit.

    An endpoint registered by a key for one brand, or with `brand`, gets only
    the events about that brand. Any other endpoint gets every event.

    A key limited to one end user registers an endpoint for that end user.
    It gets only that end user's SMS and fax events, and their numbers'
    Microsoft Teams link changes. Its `events` may list only `sms.received`,
    `sms.delivered`, `sms.failed`, `fax.received`, `fax.sent`, `fax.failed`
    and `number.teamsLinkChanged`, and any other type, or `*`, is `422`. It
    cannot set `filters`. One end user can register at most 5 endpoints. They
    do not count towards your account's 25, and a URL you already use is free
    for them.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (PostWebhooksBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostWebhooksResponse201]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PostWebhooksBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostWebhooksResponse201 | None:
    """ Register a Webhook Endpoint

     Registers an HTTPS endpoint to receive event notifications. The
    response includes the endpoint's `secret` **once**. Store it, because
    you cannot read it afterwards. You can rotate it with `PATCH`. The secret
    is the HMAC key for the `X-CN-Signature` body signature on every
    delivery. We never send the secret itself, so check the signature, not a
    header. A retry with the same `Idempotency-Key` returns the secret
    again for 24 hours only, then answers `410`.

    Endpoint URLs must use `https` on port 443 or 8443, carry no username
    or password, and name a host that already resolves to a public address
    when you register it. We refuse a private, loopback or link-local
    address, or a name that does not resolve, with `422`. An account can
    register at most 25 endpoints.

    A URL the account already has answers `409`, and `error.existingWebhookId`
    names the endpoint. Change its events with `PATCH /webhooks/{webhookId}`,
    or get a new secret with `rotateSecret`. We check this before the
    25-endpoint limit.

    An endpoint registered by a key for one brand, or with `brand`, gets only
    the events about that brand. Any other endpoint gets every event.

    A key limited to one end user registers an endpoint for that end user.
    It gets only that end user's SMS and fax events, and their numbers'
    Microsoft Teams link changes. Its `events` may list only `sms.received`,
    `sms.delivered`, `sms.failed`, `fax.received`, `fax.sent`, `fax.failed`
    and `number.teamsLinkChanged`, and any other type, or `*`, is `422`. It
    cannot set `filters`. One end user can register at most 5 endpoints. They
    do not count towards your account's 25, and a URL you already use is free
    for them.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (PostWebhooksBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostWebhooksResponse201
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
