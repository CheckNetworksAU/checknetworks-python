from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_account_user_body import UpdateAccountUserBody
from ...models.update_account_user_response_200 import UpdateAccountUserResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    user_id: str,
    *,
    body: UpdateAccountUserBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/account/users/{user_id}".format(user_id=quote(str(user_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateAccountUserResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateAccountUserResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateAccountUserResponse200]:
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
    body: UpdateAccountUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateAccountUserResponse200]:
    """ Modify Existing User

     >**Required Scope(s):** account:update

    Use this endpoint to change the name or role of a user on your Wholesale Account.

    Supply the new name or role for the user to be updated. A request to update without any changes will
    be rejected.

    A key acts as an Admin: it may give a user the Admin, Billing or Read
    Only role, never Owner or Partner, and cannot change an Owner. Any
    change to an Owner (name, email or role) is `403` with `error.code`
    `owner_protected`; a role it may not give is `422`, as in the portal.
    Names and role change together or not at all.

    A login's email address cannot be changed through the API: its own user
    changes it in the portal. A request that sends `email` is refused with
    `422` (`403 owner_protected` for an Owner).

    This is to be used to update staff accounts, not client accounts.

    Args:
        user_id (str):
        idempotency_key (str | Unset):
        body (UpdateAccountUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateAccountUserResponse200]
     """


    kwargs = _get_kwargs(
        user_id=user_id,
body=body,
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
    body: UpdateAccountUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateAccountUserResponse200 | None:
    """ Modify Existing User

     >**Required Scope(s):** account:update

    Use this endpoint to change the name or role of a user on your Wholesale Account.

    Supply the new name or role for the user to be updated. A request to update without any changes will
    be rejected.

    A key acts as an Admin: it may give a user the Admin, Billing or Read
    Only role, never Owner or Partner, and cannot change an Owner. Any
    change to an Owner (name, email or role) is `403` with `error.code`
    `owner_protected`; a role it may not give is `422`, as in the portal.
    Names and role change together or not at all.

    A login's email address cannot be changed through the API: its own user
    changes it in the portal. A request that sends `email` is refused with
    `422` (`403 owner_protected` for an Owner).

    This is to be used to update staff accounts, not client accounts.

    Args:
        user_id (str):
        idempotency_key (str | Unset):
        body (UpdateAccountUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateAccountUserResponse200
     """


    return sync_detailed(
        user_id=user_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateAccountUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateAccountUserResponse200]:
    """ Modify Existing User

     >**Required Scope(s):** account:update

    Use this endpoint to change the name or role of a user on your Wholesale Account.

    Supply the new name or role for the user to be updated. A request to update without any changes will
    be rejected.

    A key acts as an Admin: it may give a user the Admin, Billing or Read
    Only role, never Owner or Partner, and cannot change an Owner. Any
    change to an Owner (name, email or role) is `403` with `error.code`
    `owner_protected`; a role it may not give is `422`, as in the portal.
    Names and role change together or not at all.

    A login's email address cannot be changed through the API: its own user
    changes it in the portal. A request that sends `email` is refused with
    `422` (`403 owner_protected` for an Owner).

    This is to be used to update staff accounts, not client accounts.

    Args:
        user_id (str):
        idempotency_key (str | Unset):
        body (UpdateAccountUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateAccountUserResponse200]
     """


    kwargs = _get_kwargs(
        user_id=user_id,
body=body,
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
    body: UpdateAccountUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateAccountUserResponse200 | None:
    """ Modify Existing User

     >**Required Scope(s):** account:update

    Use this endpoint to change the name or role of a user on your Wholesale Account.

    Supply the new name or role for the user to be updated. A request to update without any changes will
    be rejected.

    A key acts as an Admin: it may give a user the Admin, Billing or Read
    Only role, never Owner or Partner, and cannot change an Owner. Any
    change to an Owner (name, email or role) is `403` with `error.code`
    `owner_protected`; a role it may not give is `422`, as in the portal.
    Names and role change together or not at all.

    A login's email address cannot be changed through the API: its own user
    changes it in the portal. A request that sends `email` is refused with
    `422` (`403 owner_protected` for an Owner).

    This is to be used to update staff accounts, not client accounts.

    Args:
        user_id (str):
        idempotency_key (str | Unset):
        body (UpdateAccountUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateAccountUserResponse200
     """


    return (await asyncio_detailed(
        user_id=user_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
