from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_end_user_usage_batch_body import AddEndUserUsageBatchBody
from ...models.add_end_user_usage_batch_response_201 import AddEndUserUsageBatchResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: AddEndUserUsageBatchBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/usage/batch",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AddEndUserUsageBatchResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = AddEndUserUsageBatchResponse201.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AddEndUserUsageBatchResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: AddEndUserUsageBatchBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddEndUserUsageBatchResponse201 | Error]:
    """ Add Own Usage in a Batch

     >**Required Scope(s):** retail:create

    Adds up to 500 records of usage you rated yourself, across your end
    users. Each row names its end user.

    It is all or none. If we refuse any row, nothing is added. The `422`
    names every bad row by its index from 0 (`rows.3.reference`). The rules
    for each row are those of `POST /end-users/{endUser}/usage`. We refuse a
    reference repeated within the batch too.

    An `Idempotency-Key` is required. A retry with the same key returns the
    first answer and never adds the batch twice.

    Args:
        idempotency_key (str | Unset):
        body (AddEndUserUsageBatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddEndUserUsageBatchResponse201 | Error]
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
    body: AddEndUserUsageBatchBody,
    idempotency_key: str | Unset = UNSET,

) -> AddEndUserUsageBatchResponse201 | Error | None:
    """ Add Own Usage in a Batch

     >**Required Scope(s):** retail:create

    Adds up to 500 records of usage you rated yourself, across your end
    users. Each row names its end user.

    It is all or none. If we refuse any row, nothing is added. The `422`
    names every bad row by its index from 0 (`rows.3.reference`). The rules
    for each row are those of `POST /end-users/{endUser}/usage`. We refuse a
    reference repeated within the batch too.

    An `Idempotency-Key` is required. A retry with the same key returns the
    first answer and never adds the batch twice.

    Args:
        idempotency_key (str | Unset):
        body (AddEndUserUsageBatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddEndUserUsageBatchResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: AddEndUserUsageBatchBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddEndUserUsageBatchResponse201 | Error]:
    """ Add Own Usage in a Batch

     >**Required Scope(s):** retail:create

    Adds up to 500 records of usage you rated yourself, across your end
    users. Each row names its end user.

    It is all or none. If we refuse any row, nothing is added. The `422`
    names every bad row by its index from 0 (`rows.3.reference`). The rules
    for each row are those of `POST /end-users/{endUser}/usage`. We refuse a
    reference repeated within the batch too.

    An `Idempotency-Key` is required. A retry with the same key returns the
    first answer and never adds the batch twice.

    Args:
        idempotency_key (str | Unset):
        body (AddEndUserUsageBatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddEndUserUsageBatchResponse201 | Error]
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
    body: AddEndUserUsageBatchBody,
    idempotency_key: str | Unset = UNSET,

) -> AddEndUserUsageBatchResponse201 | Error | None:
    """ Add Own Usage in a Batch

     >**Required Scope(s):** retail:create

    Adds up to 500 records of usage you rated yourself, across your end
    users. Each row names its end user.

    It is all or none. If we refuse any row, nothing is added. The `422`
    names every bad row by its index from 0 (`rows.3.reference`). The rules
    for each row are those of `POST /end-users/{endUser}/usage`. We refuse a
    reference repeated within the batch too.

    An `Idempotency-Key` is required. A retry with the same key returns the
    first answer and never adds the batch twice.

    Args:
        idempotency_key (str | Unset):
        body (AddEndUserUsageBatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddEndUserUsageBatchResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
