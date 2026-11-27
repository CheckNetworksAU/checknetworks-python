from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_account_user_body import CreateAccountUserBody
from ...models.create_account_user_response_202 import CreateAccountUserResponse202
from ...models.error import Error
from typing import cast



def _get_kwargs(
    *,
    body: CreateAccountUserBody,
    idempotency_key: str,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/account/users",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CreateAccountUserResponse202 | Error | None:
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CreateAccountUserResponse202 | Error]:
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
    idempotency_key: str,

) -> Response[CreateAccountUserResponse202 | Error]:
    """ Add New User

     >**Required Scope(s):** account:create

    Use this endpoint to invite a new user to your Wholesale Account, as the
    Users page in the portal does.

    This is to be used to add new staff, not client accounts.

    The person is sent the normal invitation email. No login exists until
    they accept it, and they choose their own password when they do; a
    `password` in the request is refused with `422`. The invitation lasts 72
    hours. Inviting the same address again replaces the open invitation.

    An `Idempotency-Key` is required, so a retry returns the first answer
    instead of sending a second email that cancels the link in the first.
    Without it the request answers `400`. A client written before 2.0.0-pre.3,
    when the key was optional here, must now send it.

    `role` is `admin`, `billing` or `readonly`. An API key assigns what an
    Administrator may, so it can never make an Owner. The account's Owners
    are emailed when a user is invited, naming the API key that made the
    request. Only an Owner can grant a key the `account:create` scope.

    Args:
        idempotency_key (str):
        body (CreateAccountUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateAccountUserResponse202 | Error]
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
    body: CreateAccountUserBody,
    idempotency_key: str,

) -> CreateAccountUserResponse202 | Error | None:
    """ Add New User

     >**Required Scope(s):** account:create

    Use this endpoint to invite a new user to your Wholesale Account, as the
    Users page in the portal does.

    This is to be used to add new staff, not client accounts.

    The person is sent the normal invitation email. No login exists until
    they accept it, and they choose their own password when they do; a
    `password` in the request is refused with `422`. The invitation lasts 72
    hours. Inviting the same address again replaces the open invitation.

    An `Idempotency-Key` is required, so a retry returns the first answer
    instead of sending a second email that cancels the link in the first.
    Without it the request answers `400`. A client written before 2.0.0-pre.3,
    when the key was optional here, must now send it.

    `role` is `admin`, `billing` or `readonly`. An API key assigns what an
    Administrator may, so it can never make an Owner. The account's Owners
    are emailed when a user is invited, naming the API key that made the
    request. Only an Owner can grant a key the `account:create` scope.

    Args:
        idempotency_key (str):
        body (CreateAccountUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateAccountUserResponse202 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateAccountUserBody,
    idempotency_key: str,

) -> Response[CreateAccountUserResponse202 | Error]:
    """ Add New User

     >**Required Scope(s):** account:create

    Use this endpoint to invite a new user to your Wholesale Account, as the
    Users page in the portal does.

    This is to be used to add new staff, not client accounts.

    The person is sent the normal invitation email. No login exists until
    they accept it, and they choose their own password when they do; a
    `password` in the request is refused with `422`. The invitation lasts 72
    hours. Inviting the same address again replaces the open invitation.

    An `Idempotency-Key` is required, so a retry returns the first answer
    instead of sending a second email that cancels the link in the first.
    Without it the request answers `400`. A client written before 2.0.0-pre.3,
    when the key was optional here, must now send it.

    `role` is `admin`, `billing` or `readonly`. An API key assigns what an
    Administrator may, so it can never make an Owner. The account's Owners
    are emailed when a user is invited, naming the API key that made the
    request. Only an Owner can grant a key the `account:create` scope.

    Args:
        idempotency_key (str):
        body (CreateAccountUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateAccountUserResponse202 | Error]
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
    body: CreateAccountUserBody,
    idempotency_key: str,

) -> CreateAccountUserResponse202 | Error | None:
    """ Add New User

     >**Required Scope(s):** account:create

    Use this endpoint to invite a new user to your Wholesale Account, as the
    Users page in the portal does.

    This is to be used to add new staff, not client accounts.

    The person is sent the normal invitation email. No login exists until
    they accept it, and they choose their own password when they do; a
    `password` in the request is refused with `422`. The invitation lasts 72
    hours. Inviting the same address again replaces the open invitation.

    An `Idempotency-Key` is required, so a retry returns the first answer
    instead of sending a second email that cancels the link in the first.
    Without it the request answers `400`. A client written before 2.0.0-pre.3,
    when the key was optional here, must now send it.

    `role` is `admin`, `billing` or `readonly`. An API key assigns what an
    Administrator may, so it can never make an Owner. The account's Owners
    are emailed when a user is invited, naming the API key that made the
    request. Only an Owner can grant a key the `account:create` scope.

    Args:
        idempotency_key (str):
        body (CreateAccountUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateAccountUserResponse202 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
