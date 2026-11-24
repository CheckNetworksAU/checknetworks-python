from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    user_id: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/account/users/{user_id}".format(user_id=quote(str(user_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | None:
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | Error]:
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
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Delete Existing User

     >**Required Scope(s):** account:delete

    Use this endpoint to delete a user on your Wholesale Account.

    **Important Note:** This will immediately delete the supplied user with no additional confirmation.
    Check Networks may be unable to recover the user after this has been run. We strongly recommend
    restricting access to this API Endpoint.

    This is to be used to delete staff accounts, not client accounts.

    A key acts as an Admin, which may never remove an Owner: the request is
    refused with `403` and `error.code` `owner_protected`. The portal's
    other refusals are a `422` naming why. The removal is audited as the
    portal's is, naming the API key.

    Args:
        user_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        user_id=user_id,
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
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Delete Existing User

     >**Required Scope(s):** account:delete

    Use this endpoint to delete a user on your Wholesale Account.

    **Important Note:** This will immediately delete the supplied user with no additional confirmation.
    Check Networks may be unable to recover the user after this has been run. We strongly recommend
    restricting access to this API Endpoint.

    This is to be used to delete staff accounts, not client accounts.

    A key acts as an Admin, which may never remove an Owner: the request is
    refused with `403` and `error.code` `owner_protected`. The portal's
    other refusals are a `422` naming why. The removal is audited as the
    portal's is, naming the API key.

    Args:
        user_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        user_id=user_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Delete Existing User

     >**Required Scope(s):** account:delete

    Use this endpoint to delete a user on your Wholesale Account.

    **Important Note:** This will immediately delete the supplied user with no additional confirmation.
    Check Networks may be unable to recover the user after this has been run. We strongly recommend
    restricting access to this API Endpoint.

    This is to be used to delete staff accounts, not client accounts.

    A key acts as an Admin, which may never remove an Owner: the request is
    refused with `403` and `error.code` `owner_protected`. The portal's
    other refusals are a `422` naming why. The removal is audited as the
    portal's is, naming the API key.

    Args:
        user_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        user_id=user_id,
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
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Delete Existing User

     >**Required Scope(s):** account:delete

    Use this endpoint to delete a user on your Wholesale Account.

    **Important Note:** This will immediately delete the supplied user with no additional confirmation.
    Check Networks may be unable to recover the user after this has been run. We strongly recommend
    restricting access to this API Endpoint.

    This is to be used to delete staff accounts, not client accounts.

    A key acts as an Admin, which may never remove an Owner: the request is
    refused with `403` and `error.code` `owner_protected`. The portal's
    other refusals are a `422` naming why. The removal is audited as the
    portal's is, naming the API key.

    Args:
        user_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        user_id=user_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
