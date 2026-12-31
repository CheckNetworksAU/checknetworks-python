from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_end_user_credit_record_file_body import CreateEndUserCreditRecordFileBody
from ...models.create_end_user_credit_record_file_response_201 import CreateEndUserCreditRecordFileResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    record_id: UUID,
    *,
    body: CreateEndUserCreditRecordFileBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/credit-records/{record_id}/files".format(end_user=quote(str(end_user), safe=""),record_id=quote(str(record_id), safe=""),),
    }

    _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateEndUserCreditRecordFileResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateEndUserCreditRecordFileResponse201.from_dict(response.json())



        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateEndUserCreditRecordFileResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    record_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserCreditRecordFileBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserCreditRecordFileResponse201 | Error]:
    """ Add a File to a Credit Record

     >**Required Scope(s):** credit-records:update

    Adds one file, such as the external credit check or the signed guarantee.
    Send `multipart/form-data` with the file as `file`. It must be a PDF,
    JPEG, PNG, email (`.eml`) or text file up to 10 MB. Every file is
    virus-scanned, and can't be removed by itself: withdraw the record
    instead. The end user never sees it.

    Args:
        end_user (str):
        record_id (UUID):
        idempotency_key (str | Unset):
        body (CreateEndUserCreditRecordFileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserCreditRecordFileResponse201 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
record_id=record_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    record_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserCreditRecordFileBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserCreditRecordFileResponse201 | Error | None:
    """ Add a File to a Credit Record

     >**Required Scope(s):** credit-records:update

    Adds one file, such as the external credit check or the signed guarantee.
    Send `multipart/form-data` with the file as `file`. It must be a PDF,
    JPEG, PNG, email (`.eml`) or text file up to 10 MB. Every file is
    virus-scanned, and can't be removed by itself: withdraw the record
    instead. The end user never sees it.

    Args:
        end_user (str):
        record_id (UUID):
        idempotency_key (str | Unset):
        body (CreateEndUserCreditRecordFileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserCreditRecordFileResponse201 | Error
     """


    return sync_detailed(
        end_user=end_user,
record_id=record_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    record_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserCreditRecordFileBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserCreditRecordFileResponse201 | Error]:
    """ Add a File to a Credit Record

     >**Required Scope(s):** credit-records:update

    Adds one file, such as the external credit check or the signed guarantee.
    Send `multipart/form-data` with the file as `file`. It must be a PDF,
    JPEG, PNG, email (`.eml`) or text file up to 10 MB. Every file is
    virus-scanned, and can't be removed by itself: withdraw the record
    instead. The end user never sees it.

    Args:
        end_user (str):
        record_id (UUID):
        idempotency_key (str | Unset):
        body (CreateEndUserCreditRecordFileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserCreditRecordFileResponse201 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
record_id=record_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    record_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserCreditRecordFileBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserCreditRecordFileResponse201 | Error | None:
    """ Add a File to a Credit Record

     >**Required Scope(s):** credit-records:update

    Adds one file, such as the external credit check or the signed guarantee.
    Send `multipart/form-data` with the file as `file`. It must be a PDF,
    JPEG, PNG, email (`.eml`) or text file up to 10 MB. Every file is
    virus-scanned, and can't be removed by itself: withdraw the record
    instead. The end user never sees it.

    Args:
        end_user (str):
        record_id (UUID):
        idempotency_key (str | Unset):
        body (CreateEndUserCreditRecordFileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserCreditRecordFileResponse201 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
record_id=record_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
