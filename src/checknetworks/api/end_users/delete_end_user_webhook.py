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
    end_user: str,
    webhook_id: UUID,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/end-users/{end_user}/webhooks/{webhook_id}".format(end_user=quote(str(end_user), safe=""),webhook_id=quote(str(webhook_id), safe=""),),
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
    end_user: str,
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Remove an End User's Webhook Endpoint

     >**Required Scope(s):** webhooks:delete

    Removes an endpoint that this end user's own keys registered. Pending
    deliveries settle without being sent, and we keep the delivery history.
    The audit log records that you removed it. An endpoint that isn't this
    end user's answers 404, the same as one that doesn't exist.

    A key limited to one end user can't call this. It removes its own
    endpoints with `DELETE /webhooks/{webhookId}`.

    Args:
        end_user (str):
        webhook_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
webhook_id=webhook_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Remove an End User's Webhook Endpoint

     >**Required Scope(s):** webhooks:delete

    Removes an endpoint that this end user's own keys registered. Pending
    deliveries settle without being sent, and we keep the delivery history.
    The audit log records that you removed it. An endpoint that isn't this
    end user's answers 404, the same as one that doesn't exist.

    A key limited to one end user can't call this. It removes its own
    endpoints with `DELETE /webhooks/{webhookId}`.

    Args:
        end_user (str):
        webhook_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        end_user=end_user,
webhook_id=webhook_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Remove an End User's Webhook Endpoint

     >**Required Scope(s):** webhooks:delete

    Removes an endpoint that this end user's own keys registered. Pending
    deliveries settle without being sent, and we keep the delivery history.
    The audit log records that you removed it. An endpoint that isn't this
    end user's answers 404, the same as one that doesn't exist.

    A key limited to one end user can't call this. It removes its own
    endpoints with `DELETE /webhooks/{webhookId}`.

    Args:
        end_user (str):
        webhook_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
webhook_id=webhook_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Remove an End User's Webhook Endpoint

     >**Required Scope(s):** webhooks:delete

    Removes an endpoint that this end user's own keys registered. Pending
    deliveries settle without being sent, and we keep the delivery history.
    The audit log records that you removed it. An endpoint that isn't this
    end user's answers 404, the same as one that doesn't exist.

    A key limited to one end user can't call this. It removes its own
    endpoints with `DELETE /webhooks/{webhookId}`.

    Args:
        end_user (str):
        webhook_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
webhook_id=webhook_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
