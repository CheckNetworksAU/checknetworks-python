from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.patch_webhook_body import PatchWebhookBody
from ...models.patch_webhook_response_200 import PatchWebhookResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    webhook_id: UUID,
    *,
    body: PatchWebhookBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/webhooks/{webhook_id}".format(webhook_id=quote(str(webhook_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PatchWebhookResponse200 | None:
    if response.status_code == 200:
        response_200 = PatchWebhookResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PatchWebhookResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PatchWebhookBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchWebhookResponse200]:
    """ Update a Webhook Endpoint

     Changes the URL or subscribed events. It can also re-enable a disabled
    endpoint with `isActive: true`, which resets the failure streak. And it
    can rotate the secret with `rotateSecret: true`. The new secret comes
    back once, in this response.

    **Rotating without dropping a delivery.** The previous secret stays valid
    for `rotationOverlapHours`. The default is `24` and the most is `168`,
    which is 7 days. `0` ends it at once. During that window every
    delivery's `X-CN-Signature` carries two signatures, the new secret's
    first: `t=<timestamp>,v1=<new>,v1=<old>`. Accept a delivery if **any**
    `v1` matches a secret you hold. You can then deploy the new secret
    whenever suits within the window. `previousSecretExpiresAt` on the
    endpoint says when the old one stops. Once your receiver checks the new
    secret, send `endRotationOverlap: true` to stop the old one at once.

    `filters` replaces the endpoint's filters. Empty lists remove them.

    `rotateSecret: true` REQUIRES an `Idempotency-Key` header. Without one
    the call answers `400`. Rotation is not naturally idempotent, and a
    client that retries a request whose response it never saw must not
    silently rotate a secret it never read. With the header set, a retry of
    the exact same request replays the already-rotated secret instead of
    minting another one, for 24 hours. After that it answers `410`
    `idempotency_response_expired`, and still rotates nothing. An update that does not rotate the secret
    runs
    without the header too. Send one on every update anyway, so a client
    never has to tell them apart.

    A key limited to one end user changes only that end user's endpoints,
    and rotates their secrets the same way. Any other endpoint is `404`. Its
    `events` may list only the SMS and fax events, and any other type, or
    `*`, is `422`. Sending `filters` is `422` too.

    Args:
        webhook_id (UUID):
        idempotency_key (str | Unset):
        body (PatchWebhookBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchWebhookResponse200]
     """


    kwargs = _get_kwargs(
        webhook_id=webhook_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PatchWebhookBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchWebhookResponse200 | None:
    """ Update a Webhook Endpoint

     Changes the URL or subscribed events. It can also re-enable a disabled
    endpoint with `isActive: true`, which resets the failure streak. And it
    can rotate the secret with `rotateSecret: true`. The new secret comes
    back once, in this response.

    **Rotating without dropping a delivery.** The previous secret stays valid
    for `rotationOverlapHours`. The default is `24` and the most is `168`,
    which is 7 days. `0` ends it at once. During that window every
    delivery's `X-CN-Signature` carries two signatures, the new secret's
    first: `t=<timestamp>,v1=<new>,v1=<old>`. Accept a delivery if **any**
    `v1` matches a secret you hold. You can then deploy the new secret
    whenever suits within the window. `previousSecretExpiresAt` on the
    endpoint says when the old one stops. Once your receiver checks the new
    secret, send `endRotationOverlap: true` to stop the old one at once.

    `filters` replaces the endpoint's filters. Empty lists remove them.

    `rotateSecret: true` REQUIRES an `Idempotency-Key` header. Without one
    the call answers `400`. Rotation is not naturally idempotent, and a
    client that retries a request whose response it never saw must not
    silently rotate a secret it never read. With the header set, a retry of
    the exact same request replays the already-rotated secret instead of
    minting another one, for 24 hours. After that it answers `410`
    `idempotency_response_expired`, and still rotates nothing. An update that does not rotate the secret
    runs
    without the header too. Send one on every update anyway, so a client
    never has to tell them apart.

    A key limited to one end user changes only that end user's endpoints,
    and rotates their secrets the same way. Any other endpoint is `404`. Its
    `events` may list only the SMS and fax events, and any other type, or
    `*`, is `422`. Sending `filters` is `422` too.

    Args:
        webhook_id (UUID):
        idempotency_key (str | Unset):
        body (PatchWebhookBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchWebhookResponse200
     """


    return sync_detailed(
        webhook_id=webhook_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PatchWebhookBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchWebhookResponse200]:
    """ Update a Webhook Endpoint

     Changes the URL or subscribed events. It can also re-enable a disabled
    endpoint with `isActive: true`, which resets the failure streak. And it
    can rotate the secret with `rotateSecret: true`. The new secret comes
    back once, in this response.

    **Rotating without dropping a delivery.** The previous secret stays valid
    for `rotationOverlapHours`. The default is `24` and the most is `168`,
    which is 7 days. `0` ends it at once. During that window every
    delivery's `X-CN-Signature` carries two signatures, the new secret's
    first: `t=<timestamp>,v1=<new>,v1=<old>`. Accept a delivery if **any**
    `v1` matches a secret you hold. You can then deploy the new secret
    whenever suits within the window. `previousSecretExpiresAt` on the
    endpoint says when the old one stops. Once your receiver checks the new
    secret, send `endRotationOverlap: true` to stop the old one at once.

    `filters` replaces the endpoint's filters. Empty lists remove them.

    `rotateSecret: true` REQUIRES an `Idempotency-Key` header. Without one
    the call answers `400`. Rotation is not naturally idempotent, and a
    client that retries a request whose response it never saw must not
    silently rotate a secret it never read. With the header set, a retry of
    the exact same request replays the already-rotated secret instead of
    minting another one, for 24 hours. After that it answers `410`
    `idempotency_response_expired`, and still rotates nothing. An update that does not rotate the secret
    runs
    without the header too. Send one on every update anyway, so a client
    never has to tell them apart.

    A key limited to one end user changes only that end user's endpoints,
    and rotates their secrets the same way. Any other endpoint is `404`. Its
    `events` may list only the SMS and fax events, and any other type, or
    `*`, is `422`. Sending `filters` is `422` too.

    Args:
        webhook_id (UUID):
        idempotency_key (str | Unset):
        body (PatchWebhookBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchWebhookResponse200]
     """


    kwargs = _get_kwargs(
        webhook_id=webhook_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PatchWebhookBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchWebhookResponse200 | None:
    """ Update a Webhook Endpoint

     Changes the URL or subscribed events. It can also re-enable a disabled
    endpoint with `isActive: true`, which resets the failure streak. And it
    can rotate the secret with `rotateSecret: true`. The new secret comes
    back once, in this response.

    **Rotating without dropping a delivery.** The previous secret stays valid
    for `rotationOverlapHours`. The default is `24` and the most is `168`,
    which is 7 days. `0` ends it at once. During that window every
    delivery's `X-CN-Signature` carries two signatures, the new secret's
    first: `t=<timestamp>,v1=<new>,v1=<old>`. Accept a delivery if **any**
    `v1` matches a secret you hold. You can then deploy the new secret
    whenever suits within the window. `previousSecretExpiresAt` on the
    endpoint says when the old one stops. Once your receiver checks the new
    secret, send `endRotationOverlap: true` to stop the old one at once.

    `filters` replaces the endpoint's filters. Empty lists remove them.

    `rotateSecret: true` REQUIRES an `Idempotency-Key` header. Without one
    the call answers `400`. Rotation is not naturally idempotent, and a
    client that retries a request whose response it never saw must not
    silently rotate a secret it never read. With the header set, a retry of
    the exact same request replays the already-rotated secret instead of
    minting another one, for 24 hours. After that it answers `410`
    `idempotency_response_expired`, and still rotates nothing. An update that does not rotate the secret
    runs
    without the header too. Send one on every update anyway, so a client
    never has to tell them apart.

    A key limited to one end user changes only that end user's endpoints,
    and rotates their secrets the same way. Any other endpoint is `404`. Its
    `events` may list only the SMS and fax events, and any other type, or
    `*`, is `422`. Sending `filters` is `422` too.

    Args:
        webhook_id (UUID):
        idempotency_key (str | Unset):
        body (PatchWebhookBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchWebhookResponse200
     """


    return (await asyncio_detailed(
        webhook_id=webhook_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
