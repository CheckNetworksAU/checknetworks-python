from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_data_sq_batch_body import CreateDataSqBatchBody
from ...models.create_data_sq_batch_response_202 import CreateDataSqBatchResponse202
from ...models.error import Error
from typing import cast



def _get_kwargs(
    *,
    body: CreateDataSqBatchBody,
    idempotency_key: str,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/sq/batches",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CreateDataSqBatchResponse202 | Error | None:
    if response.status_code == 202:
        response_202 = CreateDataSqBatchResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CreateDataSqBatchResponse202 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateDataSqBatchBody,
    idempotency_key: str,

) -> Response[CreateDataSqBatchResponse202 | Error]:
    """ Qualify a batch of premises

     >**Required Scope(s):** data:read

    Qualify up to 2,000 premises as one job, as the portal's Batch
    Qualification page does with a CSV. Each row is a location id (`locId`,
    LOC… or OPC…) or a street `address`, with your own `reference` for it.
    For a premises whose port or line is in use, `avc` and `authorityDate`
    carry the service id and customer authority date for a transfer, as the
    CSV's `avc` and `authority_date` columns do.

    The batch is accepted at once (`202`) and each row is qualified on our
    side, usually within minutes: follow it with
    `GET /data/sq/batches/{id}` until its `status` is `completed`. An
    address that does not resolve to one location is `unresolved`, not a
    refused batch.

    Batches share the portal's allowance: ten batches an hour, and a number
    of rows a day. A batch over either is refused whole with
    `409 - sq_batch_allowance_exceeded`, the portal's words in `reason`, and
    the rows left today in `remainingRows`; nothing in it is qualified or
    counted. Creating orders from a batch is not offered.

    If the batch can't be started just then, the answer is `503` and
    nothing is kept or counted: send the same request again shortly.

    Args:
        idempotency_key (str):
        body (CreateDataSqBatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateDataSqBatchResponse202 | Error]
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
    body: CreateDataSqBatchBody,
    idempotency_key: str,

) -> CreateDataSqBatchResponse202 | Error | None:
    """ Qualify a batch of premises

     >**Required Scope(s):** data:read

    Qualify up to 2,000 premises as one job, as the portal's Batch
    Qualification page does with a CSV. Each row is a location id (`locId`,
    LOC… or OPC…) or a street `address`, with your own `reference` for it.
    For a premises whose port or line is in use, `avc` and `authorityDate`
    carry the service id and customer authority date for a transfer, as the
    CSV's `avc` and `authority_date` columns do.

    The batch is accepted at once (`202`) and each row is qualified on our
    side, usually within minutes: follow it with
    `GET /data/sq/batches/{id}` until its `status` is `completed`. An
    address that does not resolve to one location is `unresolved`, not a
    refused batch.

    Batches share the portal's allowance: ten batches an hour, and a number
    of rows a day. A batch over either is refused whole with
    `409 - sq_batch_allowance_exceeded`, the portal's words in `reason`, and
    the rows left today in `remainingRows`; nothing in it is qualified or
    counted. Creating orders from a batch is not offered.

    If the batch can't be started just then, the answer is `503` and
    nothing is kept or counted: send the same request again shortly.

    Args:
        idempotency_key (str):
        body (CreateDataSqBatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateDataSqBatchResponse202 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateDataSqBatchBody,
    idempotency_key: str,

) -> Response[CreateDataSqBatchResponse202 | Error]:
    """ Qualify a batch of premises

     >**Required Scope(s):** data:read

    Qualify up to 2,000 premises as one job, as the portal's Batch
    Qualification page does with a CSV. Each row is a location id (`locId`,
    LOC… or OPC…) or a street `address`, with your own `reference` for it.
    For a premises whose port or line is in use, `avc` and `authorityDate`
    carry the service id and customer authority date for a transfer, as the
    CSV's `avc` and `authority_date` columns do.

    The batch is accepted at once (`202`) and each row is qualified on our
    side, usually within minutes: follow it with
    `GET /data/sq/batches/{id}` until its `status` is `completed`. An
    address that does not resolve to one location is `unresolved`, not a
    refused batch.

    Batches share the portal's allowance: ten batches an hour, and a number
    of rows a day. A batch over either is refused whole with
    `409 - sq_batch_allowance_exceeded`, the portal's words in `reason`, and
    the rows left today in `remainingRows`; nothing in it is qualified or
    counted. Creating orders from a batch is not offered.

    If the batch can't be started just then, the answer is `503` and
    nothing is kept or counted: send the same request again shortly.

    Args:
        idempotency_key (str):
        body (CreateDataSqBatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateDataSqBatchResponse202 | Error]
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
    body: CreateDataSqBatchBody,
    idempotency_key: str,

) -> CreateDataSqBatchResponse202 | Error | None:
    """ Qualify a batch of premises

     >**Required Scope(s):** data:read

    Qualify up to 2,000 premises as one job, as the portal's Batch
    Qualification page does with a CSV. Each row is a location id (`locId`,
    LOC… or OPC…) or a street `address`, with your own `reference` for it.
    For a premises whose port or line is in use, `avc` and `authorityDate`
    carry the service id and customer authority date for a transfer, as the
    CSV's `avc` and `authority_date` columns do.

    The batch is accepted at once (`202`) and each row is qualified on our
    side, usually within minutes: follow it with
    `GET /data/sq/batches/{id}` until its `status` is `completed`. An
    address that does not resolve to one location is `unresolved`, not a
    refused batch.

    Batches share the portal's allowance: ten batches an hour, and a number
    of rows a day. A batch over either is refused whole with
    `409 - sq_batch_allowance_exceeded`, the portal's words in `reason`, and
    the rows left today in `remainingRows`; nothing in it is qualified or
    counted. Creating orders from a batch is not offered.

    If the batch can't be started just then, the answer is `503` and
    nothing is kept or counted: send the same request again shortly.

    Args:
        idempotency_key (str):
        body (CreateDataSqBatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateDataSqBatchResponse202 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
