from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_vpn_users_body import PostVpnUsersBody
from ...models.post_vpn_users_response_202 import PostVpnUsersResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PostVpnUsersBody,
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
        "url": "/vpn/users",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostVpnUsersResponse202 | None:
    if response.status_code == 202:
        response_202 = PostVpnUsersResponse202.from_dict(response.json())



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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostVpnUsersResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostVpnUsersBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostVpnUsersResponse202]:
    """ Order VPN Users

     Orders up to 50 users in one of your groups, optionally for one of your
    end users, as the portal's order form does. Each is billed monthly from
    issue at your seat price, which the answer shows.

    An account that may not order answers `403` with the reason. That is an
    account your account manager has not enabled for VPN, or one at its
    credit limit. A staff hold on the end user answers `409`.

    While you bill your end users, seats for an end user you bill need a
    retail price for VPN users, either a price or a markup. Until you set
    one, the call answers `422` on `endUser`, saying what to set.

    We issue the users in the background, so the answer is `202`. It gives
    each user's `id` at once. The user appears under that id on `GET
    /vpn/users/{id}` as `provisioning` shortly after, and its profile is
    ready to download a minute or so later (`profileReady`). The
    `vpn.userReady` event tells you when. Until the user is made, its id
    reads as `404`.

    If our staff suspend your account or the end user before the users are
    made, the order is dropped. The users are never made and their ids stay
    `404`. The `vpn.userOrderDropped` event names them, with your
    `externalRef` and `metadata` and the reason. Their `externalRef`s are
    free, so you can order again with them once the hold is lifted.

    Send the users as `names`, or as `users` when each needs your own
    `externalRef` and `metadata`. Send one or the other, not both. A
    reference another of your VPN users holds is a `422`, and so is one
    given to two users in the order. Nothing is ordered then. A retry after
    a lost answer can find the users with `GET /vpn/users?externalRef=`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (PostVpnUsersBody): Send exactly one of `names` and `users`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostVpnUsersResponse202]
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
    body: PostVpnUsersBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostVpnUsersResponse202 | None:
    """ Order VPN Users

     Orders up to 50 users in one of your groups, optionally for one of your
    end users, as the portal's order form does. Each is billed monthly from
    issue at your seat price, which the answer shows.

    An account that may not order answers `403` with the reason. That is an
    account your account manager has not enabled for VPN, or one at its
    credit limit. A staff hold on the end user answers `409`.

    While you bill your end users, seats for an end user you bill need a
    retail price for VPN users, either a price or a markup. Until you set
    one, the call answers `422` on `endUser`, saying what to set.

    We issue the users in the background, so the answer is `202`. It gives
    each user's `id` at once. The user appears under that id on `GET
    /vpn/users/{id}` as `provisioning` shortly after, and its profile is
    ready to download a minute or so later (`profileReady`). The
    `vpn.userReady` event tells you when. Until the user is made, its id
    reads as `404`.

    If our staff suspend your account or the end user before the users are
    made, the order is dropped. The users are never made and their ids stay
    `404`. The `vpn.userOrderDropped` event names them, with your
    `externalRef` and `metadata` and the reason. Their `externalRef`s are
    free, so you can order again with them once the hold is lifted.

    Send the users as `names`, or as `users` when each needs your own
    `externalRef` and `metadata`. Send one or the other, not both. A
    reference another of your VPN users holds is a `422`, and so is one
    given to two users in the order. Nothing is ordered then. A retry after
    a lost answer can find the users with `GET /vpn/users?externalRef=`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (PostVpnUsersBody): Send exactly one of `names` and `users`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostVpnUsersResponse202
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
    body: PostVpnUsersBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostVpnUsersResponse202]:
    """ Order VPN Users

     Orders up to 50 users in one of your groups, optionally for one of your
    end users, as the portal's order form does. Each is billed monthly from
    issue at your seat price, which the answer shows.

    An account that may not order answers `403` with the reason. That is an
    account your account manager has not enabled for VPN, or one at its
    credit limit. A staff hold on the end user answers `409`.

    While you bill your end users, seats for an end user you bill need a
    retail price for VPN users, either a price or a markup. Until you set
    one, the call answers `422` on `endUser`, saying what to set.

    We issue the users in the background, so the answer is `202`. It gives
    each user's `id` at once. The user appears under that id on `GET
    /vpn/users/{id}` as `provisioning` shortly after, and its profile is
    ready to download a minute or so later (`profileReady`). The
    `vpn.userReady` event tells you when. Until the user is made, its id
    reads as `404`.

    If our staff suspend your account or the end user before the users are
    made, the order is dropped. The users are never made and their ids stay
    `404`. The `vpn.userOrderDropped` event names them, with your
    `externalRef` and `metadata` and the reason. Their `externalRef`s are
    free, so you can order again with them once the hold is lifted.

    Send the users as `names`, or as `users` when each needs your own
    `externalRef` and `metadata`. Send one or the other, not both. A
    reference another of your VPN users holds is a `422`, and so is one
    given to two users in the order. Nothing is ordered then. A retry after
    a lost answer can find the users with `GET /vpn/users?externalRef=`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (PostVpnUsersBody): Send exactly one of `names` and `users`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostVpnUsersResponse202]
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
    body: PostVpnUsersBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostVpnUsersResponse202 | None:
    """ Order VPN Users

     Orders up to 50 users in one of your groups, optionally for one of your
    end users, as the portal's order form does. Each is billed monthly from
    issue at your seat price, which the answer shows.

    An account that may not order answers `403` with the reason. That is an
    account your account manager has not enabled for VPN, or one at its
    credit limit. A staff hold on the end user answers `409`.

    While you bill your end users, seats for an end user you bill need a
    retail price for VPN users, either a price or a markup. Until you set
    one, the call answers `422` on `endUser`, saying what to set.

    We issue the users in the background, so the answer is `202`. It gives
    each user's `id` at once. The user appears under that id on `GET
    /vpn/users/{id}` as `provisioning` shortly after, and its profile is
    ready to download a minute or so later (`profileReady`). The
    `vpn.userReady` event tells you when. Until the user is made, its id
    reads as `404`.

    If our staff suspend your account or the end user before the users are
    made, the order is dropped. The users are never made and their ids stay
    `404`. The `vpn.userOrderDropped` event names them, with your
    `externalRef` and `metadata` and the reason. Their `externalRef`s are
    free, so you can order again with them once the hold is lifted.

    Send the users as `names`, or as `users` when each needs your own
    `externalRef` and `metadata`. Send one or the other, not both. A
    reference another of your VPN users holds is a `422`, and so is one
    given to two users in the order. Nothing is ordered then. A retry after
    a lost answer can find the users with `GET /vpn/users?externalRef=`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (PostVpnUsersBody): Send exactly one of `names` and `users`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostVpnUsersResponse202
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
