from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_vpn_users_body import PostVpnUsersBody
from ...models.post_vpn_users_response_202 import PostVpnUsersResponse202
from typing import cast



def _get_kwargs(
    *,
    body: PostVpnUsersBody,
    idempotency_key: str,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/vpn/users",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PostVpnUsersResponse202 | None:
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PostVpnUsersResponse202]:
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
    idempotency_key: str,

) -> Response[Error | PostVpnUsersResponse202]:
    """ Order VPN Users

     Order up to 50 users in one of your groups, optionally for one of your
    end users, as the portal's order form. Each is billed monthly from
    issue at your seat price, shown in the answer. An account that may not
    order is `403` with the reason: one your account manager has not
    enabled for VPN, or one at its credit limit. A staff hold on the end
    user is `409`. While you bill your end users, seats for an end user you
    bill need a retail price for VPN users (a price, or a markup): until
    then it is `422` on `endUser`, saying what to set.

    The users are issued in the background, so the answer is `202`: they
    are on GET /vpn/users as `provisioning` shortly after, and each
    profile is ready to download a minute or so later (`profileReady`).

    Args:
        idempotency_key (str):
        body (PostVpnUsersBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostVpnUsersResponse202]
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
    body: PostVpnUsersBody,
    idempotency_key: str,

) -> Error | PostVpnUsersResponse202 | None:
    """ Order VPN Users

     Order up to 50 users in one of your groups, optionally for one of your
    end users, as the portal's order form. Each is billed monthly from
    issue at your seat price, shown in the answer. An account that may not
    order is `403` with the reason: one your account manager has not
    enabled for VPN, or one at its credit limit. A staff hold on the end
    user is `409`. While you bill your end users, seats for an end user you
    bill need a retail price for VPN users (a price, or a markup): until
    then it is `422` on `endUser`, saying what to set.

    The users are issued in the background, so the answer is `202`: they
    are on GET /vpn/users as `provisioning` shortly after, and each
    profile is ready to download a minute or so later (`profileReady`).

    Args:
        idempotency_key (str):
        body (PostVpnUsersBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostVpnUsersResponse202
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostVpnUsersBody,
    idempotency_key: str,

) -> Response[Error | PostVpnUsersResponse202]:
    """ Order VPN Users

     Order up to 50 users in one of your groups, optionally for one of your
    end users, as the portal's order form. Each is billed monthly from
    issue at your seat price, shown in the answer. An account that may not
    order is `403` with the reason: one your account manager has not
    enabled for VPN, or one at its credit limit. A staff hold on the end
    user is `409`. While you bill your end users, seats for an end user you
    bill need a retail price for VPN users (a price, or a markup): until
    then it is `422` on `endUser`, saying what to set.

    The users are issued in the background, so the answer is `202`: they
    are on GET /vpn/users as `provisioning` shortly after, and each
    profile is ready to download a minute or so later (`profileReady`).

    Args:
        idempotency_key (str):
        body (PostVpnUsersBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostVpnUsersResponse202]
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
    body: PostVpnUsersBody,
    idempotency_key: str,

) -> Error | PostVpnUsersResponse202 | None:
    """ Order VPN Users

     Order up to 50 users in one of your groups, optionally for one of your
    end users, as the portal's order form. Each is billed monthly from
    issue at your seat price, shown in the answer. An account that may not
    order is `403` with the reason: one your account manager has not
    enabled for VPN, or one at its credit limit. A staff hold on the end
    user is `409`. While you bill your end users, seats for an end user you
    bill need a retail price for VPN users (a price, or a markup): until
    then it is `422` on `endUser`, saying what to set.

    The users are issued in the background, so the answer is `202`: they
    are on GET /vpn/users as `provisioning` shortly after, and each
    profile is ready to download a minute or so later (`profileReady`).

    Args:
        idempotency_key (str):
        body (PostVpnUsersBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostVpnUsersResponse202
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
