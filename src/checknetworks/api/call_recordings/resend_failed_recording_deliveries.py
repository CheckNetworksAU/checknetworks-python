from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.resend_failed_recording_deliveries_response_202 import ResendFailedRecordingDeliveriesResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/voice/recording-delivery/resend-failed",
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ResendFailedRecordingDeliveriesResponse202 | None:
    if response.status_code == 202:
        response_202 = ResendFailedRecordingDeliveriesResponse202.from_dict(response.json())



        return response_202

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ResendFailedRecordingDeliveriesResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ResendFailedRecordingDeliveriesResponse202]:
    """ Send Failed Recording Copies Again

     >**Required Scope(s):** voice:update, recordings:read

    Sends the call recording copies that failed for good to your storage
    again. A copy fails for good after about a day of tries. Fix the target
    first, for example with a new key through `PUT /voice/recording-delivery`,
    then call this.

    Each failed copy whose recording we still hold goes back in the queue
    with a fresh set of tries, and is sent within a few minutes. We hold a
    recording for its trunk's retention period, 90 days unless you set
    another. A copy whose recording is past that stays failed. We audit the
    request with the API key that sent it and the count.

    Answers `202` with how many copies were queued, `0` when none had
    failed. Answers `409` while delivery is paused or not set up.

    Args:
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResendFailedRecordingDeliveriesResponse202]
     """


    kwargs = _get_kwargs(
        idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | ResendFailedRecordingDeliveriesResponse202 | None:
    """ Send Failed Recording Copies Again

     >**Required Scope(s):** voice:update, recordings:read

    Sends the call recording copies that failed for good to your storage
    again. A copy fails for good after about a day of tries. Fix the target
    first, for example with a new key through `PUT /voice/recording-delivery`,
    then call this.

    Each failed copy whose recording we still hold goes back in the queue
    with a fresh set of tries, and is sent within a few minutes. We hold a
    recording for its trunk's retention period, 90 days unless you set
    another. A copy whose recording is past that stays failed. We audit the
    request with the API key that sent it and the count.

    Answers `202` with how many copies were queued, `0` when none had
    failed. Answers `409` while delivery is paused or not set up.

    Args:
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResendFailedRecordingDeliveriesResponse202
     """


    return sync_detailed(
        client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ResendFailedRecordingDeliveriesResponse202]:
    """ Send Failed Recording Copies Again

     >**Required Scope(s):** voice:update, recordings:read

    Sends the call recording copies that failed for good to your storage
    again. A copy fails for good after about a day of tries. Fix the target
    first, for example with a new key through `PUT /voice/recording-delivery`,
    then call this.

    Each failed copy whose recording we still hold goes back in the queue
    with a fresh set of tries, and is sent within a few minutes. We hold a
    recording for its trunk's retention period, 90 days unless you set
    another. A copy whose recording is past that stays failed. We audit the
    request with the API key that sent it and the count.

    Answers `202` with how many copies were queued, `0` when none had
    failed. Answers `409` while delivery is paused or not set up.

    Args:
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResendFailedRecordingDeliveriesResponse202]
     """


    kwargs = _get_kwargs(
        idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | ResendFailedRecordingDeliveriesResponse202 | None:
    """ Send Failed Recording Copies Again

     >**Required Scope(s):** voice:update, recordings:read

    Sends the call recording copies that failed for good to your storage
    again. A copy fails for good after about a day of tries. Fix the target
    first, for example with a new key through `PUT /voice/recording-delivery`,
    then call this.

    Each failed copy whose recording we still hold goes back in the queue
    with a fresh set of tries, and is sent within a few minutes. We hold a
    recording for its trunk's retention period, 90 days unless you set
    another. A copy whose recording is past that stays failed. We audit the
    request with the API key that sent it and the count.

    Answers `202` with how many copies were queued, `0` when none had
    failed. Answers `409` while delivery is paused or not set up.

    Args:
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResendFailedRecordingDeliveriesResponse202
     """


    return (await asyncio_detailed(
        client=client,
idempotency_key=idempotency_key,

    )).parsed
