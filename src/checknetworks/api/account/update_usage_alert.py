from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_usage_alert_body import UpdateUsageAlertBody
from ...models.update_usage_alert_response_200 import UpdateUsageAlertResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    alert_id: UUID,
    *,
    body: UpdateUsageAlertBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/account/usage-alerts/{alert_id}".format(alert_id=quote(str(alert_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateUsageAlertResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateUsageAlertResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateUsageAlertResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    alert_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateUsageAlertBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateUsageAlertResponse200]:
    """ Modify Usage Alert

     >**Required Scope(s):** billing:update

    Changes a usage alert. Send only the fields you change. `trunk: null`
    moves it back to the whole account.

    A new `metric` in another unit needs a new `threshold` in that unit. That
    is a change from spend to minutes or SMS, or back. Without the new
    threshold the request is `422` and the alert is left as it was. Between the
    two spend metrics, or the two counts, we keep the threshold.

    `recipients`, when you send it, replaces the alert's whole list. `[]`
    empties it. To add or remove one person, use the alert's `recipients`
    routes. A change to `channels` or `recipients` that leaves a channel with
    nobody on it is `422`. That means `email` with no address, or `sms` with no
    mobile.

    Args:
        alert_id (UUID):
        idempotency_key (str | Unset):
        body (UpdateUsageAlertBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateUsageAlertResponse200]
     """


    kwargs = _get_kwargs(
        alert_id=alert_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    alert_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateUsageAlertBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateUsageAlertResponse200 | None:
    """ Modify Usage Alert

     >**Required Scope(s):** billing:update

    Changes a usage alert. Send only the fields you change. `trunk: null`
    moves it back to the whole account.

    A new `metric` in another unit needs a new `threshold` in that unit. That
    is a change from spend to minutes or SMS, or back. Without the new
    threshold the request is `422` and the alert is left as it was. Between the
    two spend metrics, or the two counts, we keep the threshold.

    `recipients`, when you send it, replaces the alert's whole list. `[]`
    empties it. To add or remove one person, use the alert's `recipients`
    routes. A change to `channels` or `recipients` that leaves a channel with
    nobody on it is `422`. That means `email` with no address, or `sms` with no
    mobile.

    Args:
        alert_id (UUID):
        idempotency_key (str | Unset):
        body (UpdateUsageAlertBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateUsageAlertResponse200
     """


    return sync_detailed(
        alert_id=alert_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    alert_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateUsageAlertBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateUsageAlertResponse200]:
    """ Modify Usage Alert

     >**Required Scope(s):** billing:update

    Changes a usage alert. Send only the fields you change. `trunk: null`
    moves it back to the whole account.

    A new `metric` in another unit needs a new `threshold` in that unit. That
    is a change from spend to minutes or SMS, or back. Without the new
    threshold the request is `422` and the alert is left as it was. Between the
    two spend metrics, or the two counts, we keep the threshold.

    `recipients`, when you send it, replaces the alert's whole list. `[]`
    empties it. To add or remove one person, use the alert's `recipients`
    routes. A change to `channels` or `recipients` that leaves a channel with
    nobody on it is `422`. That means `email` with no address, or `sms` with no
    mobile.

    Args:
        alert_id (UUID):
        idempotency_key (str | Unset):
        body (UpdateUsageAlertBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateUsageAlertResponse200]
     """


    kwargs = _get_kwargs(
        alert_id=alert_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    alert_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateUsageAlertBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateUsageAlertResponse200 | None:
    """ Modify Usage Alert

     >**Required Scope(s):** billing:update

    Changes a usage alert. Send only the fields you change. `trunk: null`
    moves it back to the whole account.

    A new `metric` in another unit needs a new `threshold` in that unit. That
    is a change from spend to minutes or SMS, or back. Without the new
    threshold the request is `422` and the alert is left as it was. Between the
    two spend metrics, or the two counts, we keep the threshold.

    `recipients`, when you send it, replaces the alert's whole list. `[]`
    empties it. To add or remove one person, use the alert's `recipients`
    routes. A change to `channels` or `recipients` that leaves a channel with
    nobody on it is `422`. That means `email` with no address, or `sms` with no
    mobile.

    Args:
        alert_id (UUID):
        idempotency_key (str | Unset):
        body (UpdateUsageAlertBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateUsageAlertResponse200
     """


    return (await asyncio_detailed(
        alert_id=alert_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
