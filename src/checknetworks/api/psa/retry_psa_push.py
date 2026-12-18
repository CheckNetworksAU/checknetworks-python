from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.retry_psa_push_response_202 import RetryPsaPushResponse202
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    push_id: UUID,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/integrations/psa/pushes/{push_id}/retry".format(push_id=quote(str(push_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RetryPsaPushResponse202 | None:
    if response.status_code == 202:
        response_202 = RetryPsaPushResponse202.from_dict(response.json())



        return response_202

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | RetryPsaPushResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    push_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RetryPsaPushResponse202]:
    """ Retry PSA Push

     >**Required Scope(s):** integrations:update

    Sends failed charges, a failed invoice or a failed credit note to your PSA again. It is queued
    and answers `202` with the push, now `pending`; List PSA Pushes shows
    what became of it. Your PSA is given a new idempotency key for each
    attempt.

    Only a failed push can be retried: any other answers `422`. It answers
    `409` while no PSA is connected.

    Args:
        push_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RetryPsaPushResponse202]
     """


    kwargs = _get_kwargs(
        push_id=push_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    push_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | RetryPsaPushResponse202 | None:
    """ Retry PSA Push

     >**Required Scope(s):** integrations:update

    Sends failed charges, a failed invoice or a failed credit note to your PSA again. It is queued
    and answers `202` with the push, now `pending`; List PSA Pushes shows
    what became of it. Your PSA is given a new idempotency key for each
    attempt.

    Only a failed push can be retried: any other answers `422`. It answers
    `409` while no PSA is connected.

    Args:
        push_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RetryPsaPushResponse202
     """


    return sync_detailed(
        push_id=push_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    push_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RetryPsaPushResponse202]:
    """ Retry PSA Push

     >**Required Scope(s):** integrations:update

    Sends failed charges, a failed invoice or a failed credit note to your PSA again. It is queued
    and answers `202` with the push, now `pending`; List PSA Pushes shows
    what became of it. Your PSA is given a new idempotency key for each
    attempt.

    Only a failed push can be retried: any other answers `422`. It answers
    `409` while no PSA is connected.

    Args:
        push_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RetryPsaPushResponse202]
     """


    kwargs = _get_kwargs(
        push_id=push_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    push_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | RetryPsaPushResponse202 | None:
    """ Retry PSA Push

     >**Required Scope(s):** integrations:update

    Sends failed charges, a failed invoice or a failed credit note to your PSA again. It is queued
    and answers `202` with the push, now `pending`; List PSA Pushes shows
    what became of it. Your PSA is given a new idempotency key for each
    attempt.

    Only a failed push can be retried: any other answers `422`. It answers
    `409` while no PSA is connected.

    Args:
        push_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RetryPsaPushResponse202
     """


    return (await asyncio_detailed(
        push_id=push_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
