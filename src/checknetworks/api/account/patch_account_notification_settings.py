from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.patch_account_notification_settings_body import PatchAccountNotificationSettingsBody
from ...models.patch_account_notification_settings_response_200 import PatchAccountNotificationSettingsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PatchAccountNotificationSettingsBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/account/notification-settings",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PatchAccountNotificationSettingsResponse200 | None:
    if response.status_code == 200:
        response_200 = PatchAccountNotificationSettingsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PatchAccountNotificationSettingsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PatchAccountNotificationSettingsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchAccountNotificationSettingsResponse200]:
    """ Update Notification Settings

     >**Required Scope(s):** account:update

    Changes the notification address and the service offline alerts. Only
    the fields sent change; in `offlineAlerts`, only the switches sent.
    Offline alerts send `service.offline` when a live data service has been
    offline for 10 minutes and `service.online` when it is back, and, with
    `email` on, email them to the `serviceOffline` notice recipients.
    Services authenticated by the carrier's RADIUS are not covered.

    `connectionProblemAlerts.minDropouts` sets how many dropouts in 24 hours
    put a service on the daily connection problem alert, from 1 to 500. Null
    puts back the default, 10. Every change is recorded in the audit log, as
    a change in the portal is.

    Args:
        idempotency_key (str | Unset):
        body (PatchAccountNotificationSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchAccountNotificationSettingsResponse200]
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
    body: PatchAccountNotificationSettingsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchAccountNotificationSettingsResponse200 | None:
    """ Update Notification Settings

     >**Required Scope(s):** account:update

    Changes the notification address and the service offline alerts. Only
    the fields sent change; in `offlineAlerts`, only the switches sent.
    Offline alerts send `service.offline` when a live data service has been
    offline for 10 minutes and `service.online` when it is back, and, with
    `email` on, email them to the `serviceOffline` notice recipients.
    Services authenticated by the carrier's RADIUS are not covered.

    `connectionProblemAlerts.minDropouts` sets how many dropouts in 24 hours
    put a service on the daily connection problem alert, from 1 to 500. Null
    puts back the default, 10. Every change is recorded in the audit log, as
    a change in the portal is.

    Args:
        idempotency_key (str | Unset):
        body (PatchAccountNotificationSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchAccountNotificationSettingsResponse200
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PatchAccountNotificationSettingsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchAccountNotificationSettingsResponse200]:
    """ Update Notification Settings

     >**Required Scope(s):** account:update

    Changes the notification address and the service offline alerts. Only
    the fields sent change; in `offlineAlerts`, only the switches sent.
    Offline alerts send `service.offline` when a live data service has been
    offline for 10 minutes and `service.online` when it is back, and, with
    `email` on, email them to the `serviceOffline` notice recipients.
    Services authenticated by the carrier's RADIUS are not covered.

    `connectionProblemAlerts.minDropouts` sets how many dropouts in 24 hours
    put a service on the daily connection problem alert, from 1 to 500. Null
    puts back the default, 10. Every change is recorded in the audit log, as
    a change in the portal is.

    Args:
        idempotency_key (str | Unset):
        body (PatchAccountNotificationSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchAccountNotificationSettingsResponse200]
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
    body: PatchAccountNotificationSettingsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchAccountNotificationSettingsResponse200 | None:
    """ Update Notification Settings

     >**Required Scope(s):** account:update

    Changes the notification address and the service offline alerts. Only
    the fields sent change; in `offlineAlerts`, only the switches sent.
    Offline alerts send `service.offline` when a live data service has been
    offline for 10 minutes and `service.online` when it is back, and, with
    `email` on, email them to the `serviceOffline` notice recipients.
    Services authenticated by the carrier's RADIUS are not covered.

    `connectionProblemAlerts.minDropouts` sets how many dropouts in 24 hours
    put a service on the daily connection problem alert, from 1 to 500. Null
    puts back the default, 10. Every change is recorded in the audit log, as
    a change in the portal is.

    Args:
        idempotency_key (str | Unset):
        body (PatchAccountNotificationSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchAccountNotificationSettingsResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
