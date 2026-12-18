from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.revoke_own_api_key_body import RevokeOwnApiKeyBody
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: RevokeOwnApiKeyBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/account/api-keys/self/revoke",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: RevokeOwnApiKeyBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Revoke This API Key

     >**Required Scope(s):** none. Any key's token revokes that key. An OAuth
    app's token has no key here and gets 404. A key limited to one end user
    gets 403.

    Turns the calling key off for good, as Revoke does under API Keys in the
    portal. Its tokens stop working at once, including the token that asked,
    and the key mints no more. A revoked key cannot be turned back on: an
    Owner or Admin creates a new one in the portal.

    Use it when your own monitoring finds the key's secret where it should
    not be, so the key stops without waiting for someone who can sign in to
    the portal.

    Send the key's current client secret as `clientSecret`, as for
    `POST /account/api-keys/self/rotate`. During a rotation's overlap the
    previous secret is accepted too. Without `clientSecret` the call answers
    `422`, and with a wrong one `403` with code `invalid_client_secret`.

    We email the account's Owners when a key revokes itself.

    An `Idempotency-Key` is required.

    Args:
        idempotency_key (str | Unset):
        body (RevokeOwnApiKeyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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
    body: RevokeOwnApiKeyBody,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Revoke This API Key

     >**Required Scope(s):** none. Any key's token revokes that key. An OAuth
    app's token has no key here and gets 404. A key limited to one end user
    gets 403.

    Turns the calling key off for good, as Revoke does under API Keys in the
    portal. Its tokens stop working at once, including the token that asked,
    and the key mints no more. A revoked key cannot be turned back on: an
    Owner or Admin creates a new one in the portal.

    Use it when your own monitoring finds the key's secret where it should
    not be, so the key stops without waiting for someone who can sign in to
    the portal.

    Send the key's current client secret as `clientSecret`, as for
    `POST /account/api-keys/self/rotate`. During a rotation's overlap the
    previous secret is accepted too. Without `clientSecret` the call answers
    `422`, and with a wrong one `403` with code `invalid_client_secret`.

    We email the account's Owners when a key revokes itself.

    An `Idempotency-Key` is required.

    Args:
        idempotency_key (str | Unset):
        body (RevokeOwnApiKeyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: RevokeOwnApiKeyBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Revoke This API Key

     >**Required Scope(s):** none. Any key's token revokes that key. An OAuth
    app's token has no key here and gets 404. A key limited to one end user
    gets 403.

    Turns the calling key off for good, as Revoke does under API Keys in the
    portal. Its tokens stop working at once, including the token that asked,
    and the key mints no more. A revoked key cannot be turned back on: an
    Owner or Admin creates a new one in the portal.

    Use it when your own monitoring finds the key's secret where it should
    not be, so the key stops without waiting for someone who can sign in to
    the portal.

    Send the key's current client secret as `clientSecret`, as for
    `POST /account/api-keys/self/rotate`. During a rotation's overlap the
    previous secret is accepted too. Without `clientSecret` the call answers
    `422`, and with a wrong one `403` with code `invalid_client_secret`.

    We email the account's Owners when a key revokes itself.

    An `Idempotency-Key` is required.

    Args:
        idempotency_key (str | Unset):
        body (RevokeOwnApiKeyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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
    body: RevokeOwnApiKeyBody,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Revoke This API Key

     >**Required Scope(s):** none. Any key's token revokes that key. An OAuth
    app's token has no key here and gets 404. A key limited to one end user
    gets 403.

    Turns the calling key off for good, as Revoke does under API Keys in the
    portal. Its tokens stop working at once, including the token that asked,
    and the key mints no more. A revoked key cannot be turned back on: an
    Owner or Admin creates a new one in the portal.

    Use it when your own monitoring finds the key's secret where it should
    not be, so the key stops without waiting for someone who can sign in to
    the portal.

    Send the key's current client secret as `clientSecret`, as for
    `POST /account/api-keys/self/rotate`. During a rotation's overlap the
    previous secret is accepted too. Without `clientSecret` the call answers
    `422`, and with a wrong one `403` with code `invalid_client_secret`.

    We email the account's Owners when a key revokes itself.

    An `Idempotency-Key` is required.

    Args:
        idempotency_key (str | Unset):
        body (RevokeOwnApiKeyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
