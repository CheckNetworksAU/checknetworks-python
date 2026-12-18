from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_access_token_data_body import CreateAccessTokenDataBody
from ...models.create_access_token_json_body import CreateAccessTokenJsonBody
from ...models.create_access_token_response_200 import CreateAccessTokenResponse200
from ...models.create_access_token_response_400 import CreateAccessTokenResponse400
from ...models.create_access_token_response_401_type_0 import CreateAccessTokenResponse401Type0
from ...models.error import Error
from typing import cast



def _get_kwargs(
    *,
    body:    CreateAccessTokenJsonBody  |     CreateAccessTokenDataBody  | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/oauth/token",
    }

    if isinstance(body, CreateAccessTokenJsonBody):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CreateAccessTokenDataBody):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateAccessTokenResponse200 | CreateAccessTokenResponse400 | CreateAccessTokenResponse401Type0 | Error | Error | None:
    if response.status_code == 200:
        response_200 = CreateAccessTokenResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = CreateAccessTokenResponse400.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        def _parse_response_401(data: object) -> CreateAccessTokenResponse401Type0 | Error:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_401_type_0 = CreateAccessTokenResponse401Type0.from_dict(data)



                return response_401_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_401_type_1 = Error.from_dict(data)



            return response_401_type_1

        response_401 = _parse_response_401(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 405:
        response_405 = Error.from_dict(response.json())



        return response_405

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateAccessTokenResponse200 | CreateAccessTokenResponse400 | CreateAccessTokenResponse401Type0 | Error | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body:    CreateAccessTokenJsonBody  |     CreateAccessTokenDataBody  | Unset = UNSET,

) -> Response[CreateAccessTokenResponse200 | CreateAccessTokenResponse400 | CreateAccessTokenResponse401Type0 | Error | Error]:
    """ Request an Access Token

     Exchanges your API Client credentials for an access token. This is the
    first call any integration makes, and the only one that does not carry a
    bearer token.

    Tokens are valid for **one hour**. Request a new one when it expires.
    The client-credentials flow has no refresh token.

    ### Scopes

    Ask for the scopes the token needs, space-separated. A token requested
    **without** a `scope` carries none, and every endpoint refuses it with
    `403`. Request only the scopes each job needs, especially for anything
    running unattended.

    We drop scopes outside your Client's allowance silently rather than
    reject them. **The `scope` field in the response is the source of truth
    for what your token can do.** Check it first when an endpoint answers
    `403`. That error names the scope it wanted.

    ### IP allowlist

    A Client with an IP allowlist gets tokens only from an address on it. A
    request from anywhere else answers `403` with code `ip_not_allowed`.
    We answer before we check the secret, so the answer says nothing about
    whether the secret was right.

    ### Rotation and end dates

    While a rotation's overlap runs, we accept both the old and the new
    secret here. Start a rotation with `POST /account/api-keys/self/rotate`
    or Roll Secret in the portal. A token the old secret mints ends when the
    overlap does, even if that is under an hour away.

    A key may have an end date. Past it, the right secret answers `401` with
    code `key_expired`. A wrong secret answers as any wrong secret does.
    Tokens the key minted before then stop at the end date too.

    ### Rate limit

    The limit is **30 requests per minute for each `client_id` from one
    address**. Systems behind one NAT or cloud address each keep their own
    limit. A second limit is 120 per minute from one address, whatever the
    `client_id`. A token lasts an hour, so a client that reuses its token
    never comes near either.

    ### OAuth apps

    A registered OAuth app uses this endpoint for the authorization code
    grant and to refresh. For the authorization code grant, send
    `grant_type=authorization_code` with the `code` from the consent screen,
    the same `redirect_uri` and the PKCE `code_verifier`. To refresh, send
    `grant_type=refresh_token`. Both send the app's `client_id` and
    `client_secret`. The response then carries a `refresh_token` as well.

    Each refresh replaces the refresh token and the access token, so use the
    new ones. A refresh token lasts 30 days from the refresh that issued it.
    An app that refreshes at least every 30 days stays connected. One left
    idle longer must be connected again.

    Sending a replaced refresh token again is treated as a stolen copy. We
    refuse it, disconnect the app from the account with all its tokens, and
    email the account's Owners. We also refuse a refresh after the account
    revoked the app, or after we disabled it.

    An app's client cannot use `client_credentials`. See
    [OAuth apps](https://api.checknetworks.tools/docs/guides/oauth-apps/).

    Args:
        body (CreateAccessTokenJsonBody):
        body (CreateAccessTokenDataBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateAccessTokenResponse200 | CreateAccessTokenResponse400 | CreateAccessTokenResponse401Type0 | Error | Error]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body:    CreateAccessTokenJsonBody  |     CreateAccessTokenDataBody  | Unset = UNSET,

) -> CreateAccessTokenResponse200 | CreateAccessTokenResponse400 | CreateAccessTokenResponse401Type0 | Error | Error | None:
    """ Request an Access Token

     Exchanges your API Client credentials for an access token. This is the
    first call any integration makes, and the only one that does not carry a
    bearer token.

    Tokens are valid for **one hour**. Request a new one when it expires.
    The client-credentials flow has no refresh token.

    ### Scopes

    Ask for the scopes the token needs, space-separated. A token requested
    **without** a `scope` carries none, and every endpoint refuses it with
    `403`. Request only the scopes each job needs, especially for anything
    running unattended.

    We drop scopes outside your Client's allowance silently rather than
    reject them. **The `scope` field in the response is the source of truth
    for what your token can do.** Check it first when an endpoint answers
    `403`. That error names the scope it wanted.

    ### IP allowlist

    A Client with an IP allowlist gets tokens only from an address on it. A
    request from anywhere else answers `403` with code `ip_not_allowed`.
    We answer before we check the secret, so the answer says nothing about
    whether the secret was right.

    ### Rotation and end dates

    While a rotation's overlap runs, we accept both the old and the new
    secret here. Start a rotation with `POST /account/api-keys/self/rotate`
    or Roll Secret in the portal. A token the old secret mints ends when the
    overlap does, even if that is under an hour away.

    A key may have an end date. Past it, the right secret answers `401` with
    code `key_expired`. A wrong secret answers as any wrong secret does.
    Tokens the key minted before then stop at the end date too.

    ### Rate limit

    The limit is **30 requests per minute for each `client_id` from one
    address**. Systems behind one NAT or cloud address each keep their own
    limit. A second limit is 120 per minute from one address, whatever the
    `client_id`. A token lasts an hour, so a client that reuses its token
    never comes near either.

    ### OAuth apps

    A registered OAuth app uses this endpoint for the authorization code
    grant and to refresh. For the authorization code grant, send
    `grant_type=authorization_code` with the `code` from the consent screen,
    the same `redirect_uri` and the PKCE `code_verifier`. To refresh, send
    `grant_type=refresh_token`. Both send the app's `client_id` and
    `client_secret`. The response then carries a `refresh_token` as well.

    Each refresh replaces the refresh token and the access token, so use the
    new ones. A refresh token lasts 30 days from the refresh that issued it.
    An app that refreshes at least every 30 days stays connected. One left
    idle longer must be connected again.

    Sending a replaced refresh token again is treated as a stolen copy. We
    refuse it, disconnect the app from the account with all its tokens, and
    email the account's Owners. We also refuse a refresh after the account
    revoked the app, or after we disabled it.

    An app's client cannot use `client_credentials`. See
    [OAuth apps](https://api.checknetworks.tools/docs/guides/oauth-apps/).

    Args:
        body (CreateAccessTokenJsonBody):
        body (CreateAccessTokenDataBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateAccessTokenResponse200 | CreateAccessTokenResponse400 | CreateAccessTokenResponse401Type0 | Error | Error
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body:    CreateAccessTokenJsonBody  |     CreateAccessTokenDataBody  | Unset = UNSET,

) -> Response[CreateAccessTokenResponse200 | CreateAccessTokenResponse400 | CreateAccessTokenResponse401Type0 | Error | Error]:
    """ Request an Access Token

     Exchanges your API Client credentials for an access token. This is the
    first call any integration makes, and the only one that does not carry a
    bearer token.

    Tokens are valid for **one hour**. Request a new one when it expires.
    The client-credentials flow has no refresh token.

    ### Scopes

    Ask for the scopes the token needs, space-separated. A token requested
    **without** a `scope` carries none, and every endpoint refuses it with
    `403`. Request only the scopes each job needs, especially for anything
    running unattended.

    We drop scopes outside your Client's allowance silently rather than
    reject them. **The `scope` field in the response is the source of truth
    for what your token can do.** Check it first when an endpoint answers
    `403`. That error names the scope it wanted.

    ### IP allowlist

    A Client with an IP allowlist gets tokens only from an address on it. A
    request from anywhere else answers `403` with code `ip_not_allowed`.
    We answer before we check the secret, so the answer says nothing about
    whether the secret was right.

    ### Rotation and end dates

    While a rotation's overlap runs, we accept both the old and the new
    secret here. Start a rotation with `POST /account/api-keys/self/rotate`
    or Roll Secret in the portal. A token the old secret mints ends when the
    overlap does, even if that is under an hour away.

    A key may have an end date. Past it, the right secret answers `401` with
    code `key_expired`. A wrong secret answers as any wrong secret does.
    Tokens the key minted before then stop at the end date too.

    ### Rate limit

    The limit is **30 requests per minute for each `client_id` from one
    address**. Systems behind one NAT or cloud address each keep their own
    limit. A second limit is 120 per minute from one address, whatever the
    `client_id`. A token lasts an hour, so a client that reuses its token
    never comes near either.

    ### OAuth apps

    A registered OAuth app uses this endpoint for the authorization code
    grant and to refresh. For the authorization code grant, send
    `grant_type=authorization_code` with the `code` from the consent screen,
    the same `redirect_uri` and the PKCE `code_verifier`. To refresh, send
    `grant_type=refresh_token`. Both send the app's `client_id` and
    `client_secret`. The response then carries a `refresh_token` as well.

    Each refresh replaces the refresh token and the access token, so use the
    new ones. A refresh token lasts 30 days from the refresh that issued it.
    An app that refreshes at least every 30 days stays connected. One left
    idle longer must be connected again.

    Sending a replaced refresh token again is treated as a stolen copy. We
    refuse it, disconnect the app from the account with all its tokens, and
    email the account's Owners. We also refuse a refresh after the account
    revoked the app, or after we disabled it.

    An app's client cannot use `client_credentials`. See
    [OAuth apps](https://api.checknetworks.tools/docs/guides/oauth-apps/).

    Args:
        body (CreateAccessTokenJsonBody):
        body (CreateAccessTokenDataBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateAccessTokenResponse200 | CreateAccessTokenResponse400 | CreateAccessTokenResponse401Type0 | Error | Error]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body:    CreateAccessTokenJsonBody  |     CreateAccessTokenDataBody  | Unset = UNSET,

) -> CreateAccessTokenResponse200 | CreateAccessTokenResponse400 | CreateAccessTokenResponse401Type0 | Error | Error | None:
    """ Request an Access Token

     Exchanges your API Client credentials for an access token. This is the
    first call any integration makes, and the only one that does not carry a
    bearer token.

    Tokens are valid for **one hour**. Request a new one when it expires.
    The client-credentials flow has no refresh token.

    ### Scopes

    Ask for the scopes the token needs, space-separated. A token requested
    **without** a `scope` carries none, and every endpoint refuses it with
    `403`. Request only the scopes each job needs, especially for anything
    running unattended.

    We drop scopes outside your Client's allowance silently rather than
    reject them. **The `scope` field in the response is the source of truth
    for what your token can do.** Check it first when an endpoint answers
    `403`. That error names the scope it wanted.

    ### IP allowlist

    A Client with an IP allowlist gets tokens only from an address on it. A
    request from anywhere else answers `403` with code `ip_not_allowed`.
    We answer before we check the secret, so the answer says nothing about
    whether the secret was right.

    ### Rotation and end dates

    While a rotation's overlap runs, we accept both the old and the new
    secret here. Start a rotation with `POST /account/api-keys/self/rotate`
    or Roll Secret in the portal. A token the old secret mints ends when the
    overlap does, even if that is under an hour away.

    A key may have an end date. Past it, the right secret answers `401` with
    code `key_expired`. A wrong secret answers as any wrong secret does.
    Tokens the key minted before then stop at the end date too.

    ### Rate limit

    The limit is **30 requests per minute for each `client_id` from one
    address**. Systems behind one NAT or cloud address each keep their own
    limit. A second limit is 120 per minute from one address, whatever the
    `client_id`. A token lasts an hour, so a client that reuses its token
    never comes near either.

    ### OAuth apps

    A registered OAuth app uses this endpoint for the authorization code
    grant and to refresh. For the authorization code grant, send
    `grant_type=authorization_code` with the `code` from the consent screen,
    the same `redirect_uri` and the PKCE `code_verifier`. To refresh, send
    `grant_type=refresh_token`. Both send the app's `client_id` and
    `client_secret`. The response then carries a `refresh_token` as well.

    Each refresh replaces the refresh token and the access token, so use the
    new ones. A refresh token lasts 30 days from the refresh that issued it.
    An app that refreshes at least every 30 days stays connected. One left
    idle longer must be connected again.

    Sending a replaced refresh token again is treated as a stolen copy. We
    refuse it, disconnect the app from the account with all its tokens, and
    email the account's Owners. We also refuse a refresh after the account
    revoked the app, or after we disabled it.

    An app's client cannot use `client_credentials`. See
    [OAuth apps](https://api.checknetworks.tools/docs/guides/oauth-apps/).

    Args:
        body (CreateAccessTokenJsonBody):
        body (CreateAccessTokenDataBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateAccessTokenResponse200 | CreateAccessTokenResponse400 | CreateAccessTokenResponse401Type0 | Error | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
