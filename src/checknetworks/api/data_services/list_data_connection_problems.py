from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_data_connection_problems_only import check_list_data_connection_problems_only
from ...models.list_data_connection_problems_only import ListDataConnectionProblemsOnly
from ...models.list_data_connection_problems_response_200 import ListDataConnectionProblemsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    only: ListDataConnectionProblemsOnly | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_only: str | Unset = UNSET
    if not isinstance(only, Unset):
        json_only = only

    params["only"] = json_only

    params["endUser"] = end_user

    params["page"] = page

    params["perPage"] = per_page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/services/connection-problems",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListDataConnectionProblemsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListDataConnectionProblemsResponse200.from_dict(response.json())



        return response_200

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListDataConnectionProblemsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    only: ListDataConnectionProblemsOnly | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListDataConnectionProblemsResponse200]:
    """ List Connection Problems

     The live data services that are offline now, or that dropped at least 3
    times in the last 24 hours. This is the portal's Connection Problems
    page, in the same order: offline first, then the most dropouts, then the
    longest since last connected.

    `only=offline` lists the offline services. `only=unstable` lists those
    online but dropping. `endUser` narrows the list to one end user's
    services. A number that is not one of your end users is `422`.

    Only services our own RADIUS signs in are listed. A service the carrier's
    RADIUS authenticates has no sessions with us, so it never appears. A
    layer 2 handoff is offline when its path failed, or when no device has
    been seen on it for 15 minutes. It never drops out.

    The alert that emails this list once a day takes its threshold from
    `connectionProblemAlerts` on `/account/notification-settings`.

    Args:
        only (ListDataConnectionProblemsOnly | Unset):
        end_user (str | Unset):  Example: 100042.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListDataConnectionProblemsResponse200]
     """


    kwargs = _get_kwargs(
        only=only,
end_user=end_user,
page=page,
per_page=per_page,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    only: ListDataConnectionProblemsOnly | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListDataConnectionProblemsResponse200 | None:
    """ List Connection Problems

     The live data services that are offline now, or that dropped at least 3
    times in the last 24 hours. This is the portal's Connection Problems
    page, in the same order: offline first, then the most dropouts, then the
    longest since last connected.

    `only=offline` lists the offline services. `only=unstable` lists those
    online but dropping. `endUser` narrows the list to one end user's
    services. A number that is not one of your end users is `422`.

    Only services our own RADIUS signs in are listed. A service the carrier's
    RADIUS authenticates has no sessions with us, so it never appears. A
    layer 2 handoff is offline when its path failed, or when no device has
    been seen on it for 15 minutes. It never drops out.

    The alert that emails this list once a day takes its threshold from
    `connectionProblemAlerts` on `/account/notification-settings`.

    Args:
        only (ListDataConnectionProblemsOnly | Unset):
        end_user (str | Unset):  Example: 100042.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListDataConnectionProblemsResponse200
     """


    return sync_detailed(
        client=client,
only=only,
end_user=end_user,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    only: ListDataConnectionProblemsOnly | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListDataConnectionProblemsResponse200]:
    """ List Connection Problems

     The live data services that are offline now, or that dropped at least 3
    times in the last 24 hours. This is the portal's Connection Problems
    page, in the same order: offline first, then the most dropouts, then the
    longest since last connected.

    `only=offline` lists the offline services. `only=unstable` lists those
    online but dropping. `endUser` narrows the list to one end user's
    services. A number that is not one of your end users is `422`.

    Only services our own RADIUS signs in are listed. A service the carrier's
    RADIUS authenticates has no sessions with us, so it never appears. A
    layer 2 handoff is offline when its path failed, or when no device has
    been seen on it for 15 minutes. It never drops out.

    The alert that emails this list once a day takes its threshold from
    `connectionProblemAlerts` on `/account/notification-settings`.

    Args:
        only (ListDataConnectionProblemsOnly | Unset):
        end_user (str | Unset):  Example: 100042.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListDataConnectionProblemsResponse200]
     """


    kwargs = _get_kwargs(
        only=only,
end_user=end_user,
page=page,
per_page=per_page,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    only: ListDataConnectionProblemsOnly | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListDataConnectionProblemsResponse200 | None:
    """ List Connection Problems

     The live data services that are offline now, or that dropped at least 3
    times in the last 24 hours. This is the portal's Connection Problems
    page, in the same order: offline first, then the most dropouts, then the
    longest since last connected.

    `only=offline` lists the offline services. `only=unstable` lists those
    online but dropping. `endUser` narrows the list to one end user's
    services. A number that is not one of your end users is `422`.

    Only services our own RADIUS signs in are listed. A service the carrier's
    RADIUS authenticates has no sessions with us, so it never appears. A
    layer 2 handoff is offline when its path failed, or when no device has
    been seen on it for 15 minutes. It never drops out.

    The alert that emails this list once a day takes its threshold from
    `connectionProblemAlerts` on `/account/notification-settings`.

    Args:
        only (ListDataConnectionProblemsOnly | Unset):
        end_user (str | Unset):  Example: 100042.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListDataConnectionProblemsResponse200
     """


    return (await asyncio_detailed(
        client=client,
only=only,
end_user=end_user,
page=page,
per_page=per_page,

    )).parsed
