from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_usage_alert_recipient_response_201 import AddUsageAlertRecipientResponse201
from ...models.error import Error
from ...models.usage_alert_recipient_input import UsageAlertRecipientInput
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    alert_id: UUID,
    *,
    body: UsageAlertRecipientInput,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/account/usage-alerts/{alert_id}/recipients".format(alert_id=quote(str(alert_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AddUsageAlertRecipientResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = AddUsageAlertRecipientResponse201.from_dict(response.json())



        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AddUsageAlertRecipientResponse201 | Error]:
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
    body: UsageAlertRecipientInput,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddUsageAlertRecipientResponse201 | Error]:
    """ Add Usage Alert Recipient

     >**Required Scope(s):** billing:update

    Adds one person to a usage alert. Send `email` or `mobile`, not both. An
    alert takes up to 10 addresses and 10 mobiles. Someone already on the
    alert answers `422`, and so does a mobile that is not an Australian
    mobile. An alert that is not on your account answers `404`.

    Args:
        alert_id (UUID):
        idempotency_key (str | Unset):
        body (UsageAlertRecipientInput): One recipient. Send `email` or `mobile`, not both. A
            mobile may be written in any usual form, such as `0491 570 006` or `+61491570006`. One
            that is not an Australian mobile answers `422`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddUsageAlertRecipientResponse201 | Error]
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
    body: UsageAlertRecipientInput,
    idempotency_key: str | Unset = UNSET,

) -> AddUsageAlertRecipientResponse201 | Error | None:
    """ Add Usage Alert Recipient

     >**Required Scope(s):** billing:update

    Adds one person to a usage alert. Send `email` or `mobile`, not both. An
    alert takes up to 10 addresses and 10 mobiles. Someone already on the
    alert answers `422`, and so does a mobile that is not an Australian
    mobile. An alert that is not on your account answers `404`.

    Args:
        alert_id (UUID):
        idempotency_key (str | Unset):
        body (UsageAlertRecipientInput): One recipient. Send `email` or `mobile`, not both. A
            mobile may be written in any usual form, such as `0491 570 006` or `+61491570006`. One
            that is not an Australian mobile answers `422`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddUsageAlertRecipientResponse201 | Error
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
    body: UsageAlertRecipientInput,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddUsageAlertRecipientResponse201 | Error]:
    """ Add Usage Alert Recipient

     >**Required Scope(s):** billing:update

    Adds one person to a usage alert. Send `email` or `mobile`, not both. An
    alert takes up to 10 addresses and 10 mobiles. Someone already on the
    alert answers `422`, and so does a mobile that is not an Australian
    mobile. An alert that is not on your account answers `404`.

    Args:
        alert_id (UUID):
        idempotency_key (str | Unset):
        body (UsageAlertRecipientInput): One recipient. Send `email` or `mobile`, not both. A
            mobile may be written in any usual form, such as `0491 570 006` or `+61491570006`. One
            that is not an Australian mobile answers `422`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddUsageAlertRecipientResponse201 | Error]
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
    body: UsageAlertRecipientInput,
    idempotency_key: str | Unset = UNSET,

) -> AddUsageAlertRecipientResponse201 | Error | None:
    """ Add Usage Alert Recipient

     >**Required Scope(s):** billing:update

    Adds one person to a usage alert. Send `email` or `mobile`, not both. An
    alert takes up to 10 addresses and 10 mobiles. Someone already on the
    alert answers `422`, and so does a mobile that is not an Australian
    mobile. An alert that is not on your account answers `404`.

    Args:
        alert_id (UUID):
        idempotency_key (str | Unset):
        body (UsageAlertRecipientInput): One recipient. Send `email` or `mobile`, not both. A
            mobile may be written in any usual form, such as `0491 570 006` or `+61491570006`. One
            that is not an Australian mobile answers `422`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddUsageAlertRecipientResponse201 | Error
     """


    return (await asyncio_detailed(
        alert_id=alert_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
