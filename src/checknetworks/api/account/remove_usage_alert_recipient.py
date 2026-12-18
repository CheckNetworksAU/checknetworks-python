from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    alert_id: UUID,
    recipient_id: UUID,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/account/usage-alerts/{alert_id}/recipients/{recipient_id}".format(alert_id=quote(str(alert_id), safe=""),recipient_id=quote(str(recipient_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    alert_id: UUID,
    recipient_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Remove Usage Alert Recipient

     >**Required Scope(s):** billing:update

    Stops sending one usage alert to one recipient. A recipient that is not
    on this alert, or an alert that is not on your account, answers `404`.
    The last address of an alert sent by email, or the last mobile of one
    sent by SMS, answers `422`. Take that channel off the alert first.

    Args:
        alert_id (UUID):
        recipient_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        alert_id=alert_id,
recipient_id=recipient_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    alert_id: UUID,
    recipient_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Remove Usage Alert Recipient

     >**Required Scope(s):** billing:update

    Stops sending one usage alert to one recipient. A recipient that is not
    on this alert, or an alert that is not on your account, answers `404`.
    The last address of an alert sent by email, or the last mobile of one
    sent by SMS, answers `422`. Take that channel off the alert first.

    Args:
        alert_id (UUID):
        recipient_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        alert_id=alert_id,
recipient_id=recipient_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    alert_id: UUID,
    recipient_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Remove Usage Alert Recipient

     >**Required Scope(s):** billing:update

    Stops sending one usage alert to one recipient. A recipient that is not
    on this alert, or an alert that is not on your account, answers `404`.
    The last address of an alert sent by email, or the last mobile of one
    sent by SMS, answers `422`. Take that channel off the alert first.

    Args:
        alert_id (UUID):
        recipient_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        alert_id=alert_id,
recipient_id=recipient_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    alert_id: UUID,
    recipient_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Remove Usage Alert Recipient

     >**Required Scope(s):** billing:update

    Stops sending one usage alert to one recipient. A recipient that is not
    on this alert, or an alert that is not on your account, answers `404`.
    The last address of an alert sent by email, or the last mobile of one
    sent by SMS, answers `422`. Take that channel off the alert first.

    Args:
        alert_id (UUID):
        recipient_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        alert_id=alert_id,
recipient_id=recipient_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
