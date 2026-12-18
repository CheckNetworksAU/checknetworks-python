from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.rotate_own_api_key_body import RotateOwnApiKeyBody
from ...models.rotate_own_api_key_response_200 import RotateOwnApiKeyResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: RotateOwnApiKeyBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/account/api-keys/self/rotate",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RotateOwnApiKeyResponse200 | None:
    if response.status_code == 200:
        response_200 = RotateOwnApiKeyResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | RotateOwnApiKeyResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: RotateOwnApiKeyBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RotateOwnApiKeyResponse200]:
    """ Rotate This API Key's Secret

     >**Required Scope(s):** none. Any key's token rotates that key. An OAuth
    app's token has no key here and gets 404.

    Gives the calling key a new secret. The secret is returned in this
    response only, so store it before anything else. Use this to roll a secret
    on a schedule without an outage.

    Send the key's current client secret as `clientSecret`, the secret you
    request tokens with. A token alone is not enough, so a token that leaks
    from a log cannot be turned into a lasting secret. During a rotation's
    overlap the previous secret is accepted too. Without `clientSecret` the
    call answers `422`, and with a wrong one `403` with code
    `invalid_client_secret`. Nothing is rotated. This field became required
    in 2.0.0-pre.10.

    `rotationOverlapHours` is 0 to 168, and the default is 24. It keeps the old
    secret working for that long. Both secrets mint tokens, and tokens from
    before the rotation keep working, until `result.previousSecretExpiresAt`. A
    token the old secret mints in the overlap ends with it. With `0`, the old
    secret and every token minted with it stop at once, including the token
    that asked. Rotating again ends the earlier overlap. Only the secret just
    replaced still works.

    We email the account's Owners each time a key rotates itself.

    An `Idempotency-Key` is required. A retry with the same key within 24
    hours returns the same new secret and does not rotate again. After 24
    hours it answers `410` `idempotency_response_expired`, and still does not
    rotate again.

    Args:
        idempotency_key (str | Unset):
        body (RotateOwnApiKeyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RotateOwnApiKeyResponse200]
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
    body: RotateOwnApiKeyBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | RotateOwnApiKeyResponse200 | None:
    """ Rotate This API Key's Secret

     >**Required Scope(s):** none. Any key's token rotates that key. An OAuth
    app's token has no key here and gets 404.

    Gives the calling key a new secret. The secret is returned in this
    response only, so store it before anything else. Use this to roll a secret
    on a schedule without an outage.

    Send the key's current client secret as `clientSecret`, the secret you
    request tokens with. A token alone is not enough, so a token that leaks
    from a log cannot be turned into a lasting secret. During a rotation's
    overlap the previous secret is accepted too. Without `clientSecret` the
    call answers `422`, and with a wrong one `403` with code
    `invalid_client_secret`. Nothing is rotated. This field became required
    in 2.0.0-pre.10.

    `rotationOverlapHours` is 0 to 168, and the default is 24. It keeps the old
    secret working for that long. Both secrets mint tokens, and tokens from
    before the rotation keep working, until `result.previousSecretExpiresAt`. A
    token the old secret mints in the overlap ends with it. With `0`, the old
    secret and every token minted with it stop at once, including the token
    that asked. Rotating again ends the earlier overlap. Only the secret just
    replaced still works.

    We email the account's Owners each time a key rotates itself.

    An `Idempotency-Key` is required. A retry with the same key within 24
    hours returns the same new secret and does not rotate again. After 24
    hours it answers `410` `idempotency_response_expired`, and still does not
    rotate again.

    Args:
        idempotency_key (str | Unset):
        body (RotateOwnApiKeyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RotateOwnApiKeyResponse200
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: RotateOwnApiKeyBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RotateOwnApiKeyResponse200]:
    """ Rotate This API Key's Secret

     >**Required Scope(s):** none. Any key's token rotates that key. An OAuth
    app's token has no key here and gets 404.

    Gives the calling key a new secret. The secret is returned in this
    response only, so store it before anything else. Use this to roll a secret
    on a schedule without an outage.

    Send the key's current client secret as `clientSecret`, the secret you
    request tokens with. A token alone is not enough, so a token that leaks
    from a log cannot be turned into a lasting secret. During a rotation's
    overlap the previous secret is accepted too. Without `clientSecret` the
    call answers `422`, and with a wrong one `403` with code
    `invalid_client_secret`. Nothing is rotated. This field became required
    in 2.0.0-pre.10.

    `rotationOverlapHours` is 0 to 168, and the default is 24. It keeps the old
    secret working for that long. Both secrets mint tokens, and tokens from
    before the rotation keep working, until `result.previousSecretExpiresAt`. A
    token the old secret mints in the overlap ends with it. With `0`, the old
    secret and every token minted with it stop at once, including the token
    that asked. Rotating again ends the earlier overlap. Only the secret just
    replaced still works.

    We email the account's Owners each time a key rotates itself.

    An `Idempotency-Key` is required. A retry with the same key within 24
    hours returns the same new secret and does not rotate again. After 24
    hours it answers `410` `idempotency_response_expired`, and still does not
    rotate again.

    Args:
        idempotency_key (str | Unset):
        body (RotateOwnApiKeyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RotateOwnApiKeyResponse200]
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
    body: RotateOwnApiKeyBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | RotateOwnApiKeyResponse200 | None:
    """ Rotate This API Key's Secret

     >**Required Scope(s):** none. Any key's token rotates that key. An OAuth
    app's token has no key here and gets 404.

    Gives the calling key a new secret. The secret is returned in this
    response only, so store it before anything else. Use this to roll a secret
    on a schedule without an outage.

    Send the key's current client secret as `clientSecret`, the secret you
    request tokens with. A token alone is not enough, so a token that leaks
    from a log cannot be turned into a lasting secret. During a rotation's
    overlap the previous secret is accepted too. Without `clientSecret` the
    call answers `422`, and with a wrong one `403` with code
    `invalid_client_secret`. Nothing is rotated. This field became required
    in 2.0.0-pre.10.

    `rotationOverlapHours` is 0 to 168, and the default is 24. It keeps the old
    secret working for that long. Both secrets mint tokens, and tokens from
    before the rotation keep working, until `result.previousSecretExpiresAt`. A
    token the old secret mints in the overlap ends with it. With `0`, the old
    secret and every token minted with it stop at once, including the token
    that asked. Rotating again ends the earlier overlap. Only the secret just
    replaced still works.

    We email the account's Owners each time a key rotates itself.

    An `Idempotency-Key` is required. A retry with the same key within 24
    hours returns the same new secret and does not rotate again. After 24
    hours it answers `410` `idempotency_response_expired`, and still does not
    rotate again.

    Args:
        idempotency_key (str | Unset):
        body (RotateOwnApiKeyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RotateOwnApiKeyResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
