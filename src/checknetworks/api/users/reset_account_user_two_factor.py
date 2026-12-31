from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.reset_account_user_two_factor_response_200 import ResetAccountUserTwoFactorResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    user_id: str,
    *,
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
        "url": "/account/users/{user_id}/two-factor-reset".format(user_id=quote(str(user_id), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ResetAccountUserTwoFactorResponse200 | None:
    if response.status_code == 200:
        response_200 = ResetAccountUserTwoFactorResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ResetAccountUserTwoFactorResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ResetAccountUserTwoFactorResponse200]:
    """ Reset A User's Two-Factor

     >**Required Scope(s):** account:update

    Clears a staff user's second factor, for someone who has lost their
    device. They set it up again the next time they sign in. On an account
    that requires two-factor, they cannot go further until they do.

    You cannot reset an Owner's two-factor through the API. It answers `403`
    with `owner_protected`. Another Owner resets it in the portal. `reset` is
    `false` when the user had no second factor.

    With `brand`, it resets only someone whose brands are all that one.
    Someone who works on other brands too answers `422`, as they sign in to
    all of them with the same second factor.

    Args:
        user_id (str):
        brand (str | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResetAccountUserTwoFactorResponse200]
     """


    kwargs = _get_kwargs(
        user_id=user_id,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    user_id: str,
    *,
    client: AuthenticatedClient,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | ResetAccountUserTwoFactorResponse200 | None:
    """ Reset A User's Two-Factor

     >**Required Scope(s):** account:update

    Clears a staff user's second factor, for someone who has lost their
    device. They set it up again the next time they sign in. On an account
    that requires two-factor, they cannot go further until they do.

    You cannot reset an Owner's two-factor through the API. It answers `403`
    with `owner_protected`. Another Owner resets it in the portal. `reset` is
    `false` when the user had no second factor.

    With `brand`, it resets only someone whose brands are all that one.
    Someone who works on other brands too answers `422`, as they sign in to
    all of them with the same second factor.

    Args:
        user_id (str):
        brand (str | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResetAccountUserTwoFactorResponse200
     """


    return sync_detailed(
        user_id=user_id,
client=client,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ResetAccountUserTwoFactorResponse200]:
    """ Reset A User's Two-Factor

     >**Required Scope(s):** account:update

    Clears a staff user's second factor, for someone who has lost their
    device. They set it up again the next time they sign in. On an account
    that requires two-factor, they cannot go further until they do.

    You cannot reset an Owner's two-factor through the API. It answers `403`
    with `owner_protected`. Another Owner resets it in the portal. `reset` is
    `false` when the user had no second factor.

    With `brand`, it resets only someone whose brands are all that one.
    Someone who works on other brands too answers `422`, as they sign in to
    all of them with the same second factor.

    Args:
        user_id (str):
        brand (str | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResetAccountUserTwoFactorResponse200]
     """


    kwargs = _get_kwargs(
        user_id=user_id,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    user_id: str,
    *,
    client: AuthenticatedClient,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | ResetAccountUserTwoFactorResponse200 | None:
    """ Reset A User's Two-Factor

     >**Required Scope(s):** account:update

    Clears a staff user's second factor, for someone who has lost their
    device. They set it up again the next time they sign in. On an account
    that requires two-factor, they cannot go further until they do.

    You cannot reset an Owner's two-factor through the API. It answers `403`
    with `owner_protected`. Another Owner resets it in the portal. `reset` is
    `false` when the user had no second factor.

    With `brand`, it resets only someone whose brands are all that one.
    Someone who works on other brands too answers `422`, as they sign in to
    all of them with the same second factor.

    Args:
        user_id (str):
        brand (str | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResetAccountUserTwoFactorResponse200
     """


    return (await asyncio_detailed(
        user_id=user_id,
client=client,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
