from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_account_user_body import CreateAccountUserBody
from ...models.create_account_user_response_202 import CreateAccountUserResponse202
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateAccountUserBody,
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
        "url": "/account/users",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateAccountUserResponse202 | Error | None:
    if response.status_code == 202:
        response_202 = CreateAccountUserResponse202.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateAccountUserResponse202 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateAccountUserBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateAccountUserResponse202 | Error]:
    """ Add New User

     >**Required Scope(s):** account:create

    Invites a new user to your wholesale account, as the Users page in the
    portal does.

    This is for adding staff, not your clients' users.

    We send the person the normal invitation email. No login exists until
    they accept it. The page they accept on opens with the name you gave, for
    them to correct. They choose their own password then, and a `password` in
    the request is refused with `422`. The invitation lasts 72 hours. Inviting
    the same address again replaces the open invitation.

    An `Idempotency-Key` is required. A retry then returns the first answer,
    and does not send a second email that cancels the link in the first.
    Without the key the request answers `400`. A client written before
    2.0.0-pre.3, when the key was optional here, must now send it.

    `role` is `admin`, `billing` or `readonly`. An API key may assign only what
    an Administrator may, so it can never make an Owner. We email the account's
    Owners when a user is invited, naming the API key that made the request.
    Only an Owner can grant a key the `account:create` scope.

    `brands` limits them to some of your brands. Leave it out and they have
    every brand, or the one in the `brand` parameter when you send it.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateAccountUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateAccountUserResponse202 | Error]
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
    body: CreateAccountUserBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateAccountUserResponse202 | Error | None:
    """ Add New User

     >**Required Scope(s):** account:create

    Invites a new user to your wholesale account, as the Users page in the
    portal does.

    This is for adding staff, not your clients' users.

    We send the person the normal invitation email. No login exists until
    they accept it. The page they accept on opens with the name you gave, for
    them to correct. They choose their own password then, and a `password` in
    the request is refused with `422`. The invitation lasts 72 hours. Inviting
    the same address again replaces the open invitation.

    An `Idempotency-Key` is required. A retry then returns the first answer,
    and does not send a second email that cancels the link in the first.
    Without the key the request answers `400`. A client written before
    2.0.0-pre.3, when the key was optional here, must now send it.

    `role` is `admin`, `billing` or `readonly`. An API key may assign only what
    an Administrator may, so it can never make an Owner. We email the account's
    Owners when a user is invited, naming the API key that made the request.
    Only an Owner can grant a key the `account:create` scope.

    `brands` limits them to some of your brands. Leave it out and they have
    every brand, or the one in the `brand` parameter when you send it.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateAccountUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateAccountUserResponse202 | Error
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
    body: CreateAccountUserBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateAccountUserResponse202 | Error]:
    """ Add New User

     >**Required Scope(s):** account:create

    Invites a new user to your wholesale account, as the Users page in the
    portal does.

    This is for adding staff, not your clients' users.

    We send the person the normal invitation email. No login exists until
    they accept it. The page they accept on opens with the name you gave, for
    them to correct. They choose their own password then, and a `password` in
    the request is refused with `422`. The invitation lasts 72 hours. Inviting
    the same address again replaces the open invitation.

    An `Idempotency-Key` is required. A retry then returns the first answer,
    and does not send a second email that cancels the link in the first.
    Without the key the request answers `400`. A client written before
    2.0.0-pre.3, when the key was optional here, must now send it.

    `role` is `admin`, `billing` or `readonly`. An API key may assign only what
    an Administrator may, so it can never make an Owner. We email the account's
    Owners when a user is invited, naming the API key that made the request.
    Only an Owner can grant a key the `account:create` scope.

    `brands` limits them to some of your brands. Leave it out and they have
    every brand, or the one in the `brand` parameter when you send it.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateAccountUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateAccountUserResponse202 | Error]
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
    body: CreateAccountUserBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateAccountUserResponse202 | Error | None:
    """ Add New User

     >**Required Scope(s):** account:create

    Invites a new user to your wholesale account, as the Users page in the
    portal does.

    This is for adding staff, not your clients' users.

    We send the person the normal invitation email. No login exists until
    they accept it. The page they accept on opens with the name you gave, for
    them to correct. They choose their own password then, and a `password` in
    the request is refused with `422`. The invitation lasts 72 hours. Inviting
    the same address again replaces the open invitation.

    An `Idempotency-Key` is required. A retry then returns the first answer,
    and does not send a second email that cancels the link in the first.
    Without the key the request answers `400`. A client written before
    2.0.0-pre.3, when the key was optional here, must now send it.

    `role` is `admin`, `billing` or `readonly`. An API key may assign only what
    an Administrator may, so it can never make an Owner. We email the account's
    Owners when a user is invited, naming the API key that made the request.
    Only an Owner can grant a key the `account:create` scope.

    `brands` limits them to some of your brands. Leave it out and they have
    every brand, or the one in the `brand` parameter when you send it.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateAccountUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateAccountUserResponse202 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
