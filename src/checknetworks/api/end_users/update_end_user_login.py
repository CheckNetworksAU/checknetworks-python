from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_end_user_login_body import UpdateEndUserLoginBody
from ...models.update_end_user_login_response_200 import UpdateEndUserLoginResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    login_id: str,
    *,
    body: UpdateEndUserLoginBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/end-users/{end_user}/logins/{login_id}".format(end_user=quote(str(end_user), safe=""),login_id=quote(str(login_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateEndUserLoginResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateEndUserLoginResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateEndUserLoginResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    login_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateEndUserLoginBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateEndUserLoginResponse200]:
    """ Change an End User Login's Name or Permissions

     >**Required Scope(s):** end-users:update, end-users:sign-in

    Changes what the login can do, its name, or both. Send at least one of
    `permissions`, `role`, `firstName` and `lastName`, and not both
    `permissions` and `role`. `permissions` replaces the whole list. What you
    leave out stays as it is.

    A permission can widen a way into the portal, so you need
    `end-users:sign-in` as well as `end-users:update`. Taking `logins` from
    the only login that has it answers 422, and the name is not changed
    either.

    Args:
        end_user (str):
        login_id (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserLoginBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateEndUserLoginResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
login_id=login_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    login_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateEndUserLoginBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateEndUserLoginResponse200 | None:
    """ Change an End User Login's Name or Permissions

     >**Required Scope(s):** end-users:update, end-users:sign-in

    Changes what the login can do, its name, or both. Send at least one of
    `permissions`, `role`, `firstName` and `lastName`, and not both
    `permissions` and `role`. `permissions` replaces the whole list. What you
    leave out stays as it is.

    A permission can widen a way into the portal, so you need
    `end-users:sign-in` as well as `end-users:update`. Taking `logins` from
    the only login that has it answers 422, and the name is not changed
    either.

    Args:
        end_user (str):
        login_id (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserLoginBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateEndUserLoginResponse200
     """


    return sync_detailed(
        end_user=end_user,
login_id=login_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    login_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateEndUserLoginBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateEndUserLoginResponse200]:
    """ Change an End User Login's Name or Permissions

     >**Required Scope(s):** end-users:update, end-users:sign-in

    Changes what the login can do, its name, or both. Send at least one of
    `permissions`, `role`, `firstName` and `lastName`, and not both
    `permissions` and `role`. `permissions` replaces the whole list. What you
    leave out stays as it is.

    A permission can widen a way into the portal, so you need
    `end-users:sign-in` as well as `end-users:update`. Taking `logins` from
    the only login that has it answers 422, and the name is not changed
    either.

    Args:
        end_user (str):
        login_id (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserLoginBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateEndUserLoginResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
login_id=login_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    login_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateEndUserLoginBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateEndUserLoginResponse200 | None:
    """ Change an End User Login's Name or Permissions

     >**Required Scope(s):** end-users:update, end-users:sign-in

    Changes what the login can do, its name, or both. Send at least one of
    `permissions`, `role`, `firstName` and `lastName`, and not both
    `permissions` and `role`. `permissions` replaces the whole list. What you
    leave out stays as it is.

    A permission can widen a way into the portal, so you need
    `end-users:sign-in` as well as `end-users:update`. Taking `logins` from
    the only login that has it answers 422, and the name is not changed
    either.

    Args:
        end_user (str):
        login_id (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserLoginBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateEndUserLoginResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
login_id=login_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
