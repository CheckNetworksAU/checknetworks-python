from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_account_user_notification_preferences_response_200 import GetAccountUserNotificationPreferencesResponse200
from typing import cast



def _get_kwargs(
    user_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/users/{user_id}/notification-preferences".format(user_id=quote(str(user_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetAccountUserNotificationPreferencesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAccountUserNotificationPreferencesResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetAccountUserNotificationPreferencesResponse200]:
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

) -> Response[Error | GetAccountUserNotificationPreferencesResponse200]:
    """ Get A User's Notice Choices

     >**Required Scope(s):** account:read

    Returns, for each notice a staff user can receive, the channels it can use
    and the one they chose. The choice is `none` when they turned it off. You
    can only read them here. Each user sets their own under Notifications in
    the portal.

    Args:
        user_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountUserNotificationPreferencesResponse200]
     """


    kwargs = _get_kwargs(
        user_id=user_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    user_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetAccountUserNotificationPreferencesResponse200 | None:
    """ Get A User's Notice Choices

     >**Required Scope(s):** account:read

    Returns, for each notice a staff user can receive, the channels it can use
    and the one they chose. The choice is `none` when they turned it off. You
    can only read them here. Each user sets their own under Notifications in
    the portal.

    Args:
        user_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountUserNotificationPreferencesResponse200
     """


    return sync_detailed(
        user_id=user_id,
client=client,

    ).parsed

async def asyncio_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetAccountUserNotificationPreferencesResponse200]:
    """ Get A User's Notice Choices

     >**Required Scope(s):** account:read

    Returns, for each notice a staff user can receive, the channels it can use
    and the one they chose. The choice is `none` when they turned it off. You
    can only read them here. Each user sets their own under Notifications in
    the portal.

    Args:
        user_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountUserNotificationPreferencesResponse200]
     """


    kwargs = _get_kwargs(
        user_id=user_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    user_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetAccountUserNotificationPreferencesResponse200 | None:
    """ Get A User's Notice Choices

     >**Required Scope(s):** account:read

    Returns, for each notice a staff user can receive, the channels it can use
    and the one they chose. The choice is `none` when they turned it off. You
    can only read them here. Each user sets their own under Notifications in
    the portal.

    Args:
        user_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountUserNotificationPreferencesResponse200
     """


    return (await asyncio_detailed(
        user_id=user_id,
client=client,

    )).parsed
