from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_usage_alerts_response_200 import ListUsageAlertsResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/usage-alerts",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListUsageAlertsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListUsageAlertsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListUsageAlertsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | ListUsageAlertsResponse200]:
    """ List Usage Alerts

     >**Required Scope(s):** billing:read

    Returns the usage alerts on your account. They are the ones under
    Notifications in Company Settings. A usage alert watches your call spend
    today or this month, your minutes this month or your SMS this month. It
    watches the whole account or, for calls, one trunk. When it reaches its
    threshold we tell the alert's own recipients, once for that day or month.
    We also send a
    [Usage Alert Triggered](#tag/Webhook-Events-Usage/operation/webhook_usage_alert_triggered)
    event. We check alerts every 15 minutes.

    Usage alerts are notices only. They never stop calls. Your credit limit
    is what stops calls.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListUsageAlertsResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,

) -> Error | ListUsageAlertsResponse200 | None:
    """ List Usage Alerts

     >**Required Scope(s):** billing:read

    Returns the usage alerts on your account. They are the ones under
    Notifications in Company Settings. A usage alert watches your call spend
    today or this month, your minutes this month or your SMS this month. It
    watches the whole account or, for calls, one trunk. When it reaches its
    threshold we tell the alert's own recipients, once for that day or month.
    We also send a
    [Usage Alert Triggered](#tag/Webhook-Events-Usage/operation/webhook_usage_alert_triggered)
    event. We check alerts every 15 minutes.

    Usage alerts are notices only. They never stop calls. Your credit limit
    is what stops calls.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListUsageAlertsResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | ListUsageAlertsResponse200]:
    """ List Usage Alerts

     >**Required Scope(s):** billing:read

    Returns the usage alerts on your account. They are the ones under
    Notifications in Company Settings. A usage alert watches your call spend
    today or this month, your minutes this month or your SMS this month. It
    watches the whole account or, for calls, one trunk. When it reaches its
    threshold we tell the alert's own recipients, once for that day or month.
    We also send a
    [Usage Alert Triggered](#tag/Webhook-Events-Usage/operation/webhook_usage_alert_triggered)
    event. We check alerts every 15 minutes.

    Usage alerts are notices only. They never stop calls. Your credit limit
    is what stops calls.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListUsageAlertsResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,

) -> Error | ListUsageAlertsResponse200 | None:
    """ List Usage Alerts

     >**Required Scope(s):** billing:read

    Returns the usage alerts on your account. They are the ones under
    Notifications in Company Settings. A usage alert watches your call spend
    today or this month, your minutes this month or your SMS this month. It
    watches the whole account or, for calls, one trunk. When it reaches its
    threshold we tell the alert's own recipients, once for that day or month.
    We also send a
    [Usage Alert Triggered](#tag/Webhook-Events-Usage/operation/webhook_usage_alert_triggered)
    event. We check alerts every 15 minutes.

    Usage alerts are notices only. They never stop calls. Your credit limit
    is what stops calls.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListUsageAlertsResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
