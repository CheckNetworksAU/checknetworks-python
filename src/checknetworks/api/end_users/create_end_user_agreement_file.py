from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_end_user_agreement_file_body import CreateEndUserAgreementFileBody
from ...models.create_end_user_agreement_file_response_201 import CreateEndUserAgreementFileResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    agreement_id: UUID,
    *,
    body: CreateEndUserAgreementFileBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/agreements/{agreement_id}/files".format(end_user=quote(str(end_user), safe=""),agreement_id=quote(str(agreement_id), safe=""),),
    }

    _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateEndUserAgreementFileResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateEndUserAgreementFileResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateEndUserAgreementFileResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    agreement_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserAgreementFileBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserAgreementFileResponse201 | Error]:
    """ Add a File to an End User's Agreement

     >**Required Scope(s):** end-users:update

    Adds one file to the agreement: the signed contract, the confirmation
    email or the recording. Send `multipart/form-data` with the file as
    `file`. It must be a PDF, JPEG, PNG, email (`.eml`), text, MP3, WAV, M4A
    or MP4 file up to 10 MB.

    The end user can download it from their portal, so check it is theirs. A
    file can't be removed by itself: withdraw the agreement instead. Every
    file is virus-scanned.

    Args:
        end_user (str):
        agreement_id (UUID):
        idempotency_key (str | Unset):
        body (CreateEndUserAgreementFileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserAgreementFileResponse201 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
agreement_id=agreement_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    agreement_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserAgreementFileBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserAgreementFileResponse201 | Error | None:
    """ Add a File to an End User's Agreement

     >**Required Scope(s):** end-users:update

    Adds one file to the agreement: the signed contract, the confirmation
    email or the recording. Send `multipart/form-data` with the file as
    `file`. It must be a PDF, JPEG, PNG, email (`.eml`), text, MP3, WAV, M4A
    or MP4 file up to 10 MB.

    The end user can download it from their portal, so check it is theirs. A
    file can't be removed by itself: withdraw the agreement instead. Every
    file is virus-scanned.

    Args:
        end_user (str):
        agreement_id (UUID):
        idempotency_key (str | Unset):
        body (CreateEndUserAgreementFileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserAgreementFileResponse201 | Error
     """


    return sync_detailed(
        end_user=end_user,
agreement_id=agreement_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    agreement_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserAgreementFileBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserAgreementFileResponse201 | Error]:
    """ Add a File to an End User's Agreement

     >**Required Scope(s):** end-users:update

    Adds one file to the agreement: the signed contract, the confirmation
    email or the recording. Send `multipart/form-data` with the file as
    `file`. It must be a PDF, JPEG, PNG, email (`.eml`), text, MP3, WAV, M4A
    or MP4 file up to 10 MB.

    The end user can download it from their portal, so check it is theirs. A
    file can't be removed by itself: withdraw the agreement instead. Every
    file is virus-scanned.

    Args:
        end_user (str):
        agreement_id (UUID):
        idempotency_key (str | Unset):
        body (CreateEndUserAgreementFileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserAgreementFileResponse201 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
agreement_id=agreement_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    agreement_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserAgreementFileBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserAgreementFileResponse201 | Error | None:
    """ Add a File to an End User's Agreement

     >**Required Scope(s):** end-users:update

    Adds one file to the agreement: the signed contract, the confirmation
    email or the recording. Send `multipart/form-data` with the file as
    `file`. It must be a PDF, JPEG, PNG, email (`.eml`), text, MP3, WAV, M4A
    or MP4 file up to 10 MB.

    The end user can download it from their portal, so check it is theirs. A
    file can't be removed by itself: withdraw the agreement instead. Every
    file is virus-scanned.

    Args:
        end_user (str):
        agreement_id (UUID):
        idempotency_key (str | Unset):
        body (CreateEndUserAgreementFileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserAgreementFileResponse201 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
agreement_id=agreement_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
