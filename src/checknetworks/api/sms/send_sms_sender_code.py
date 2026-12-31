from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.send_sms_sender_code_response_200 import SendSmsSenderCodeResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/sms/senders/{id}/verification-code".format(id=quote(str(id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SendSmsSenderCodeResponse200 | None:
    if response.status_code == 200:
        response_200 = SendSmsSenderCodeResponse200.from_dict(response.json())



        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SendSmsSenderCodeResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SendSmsSenderCodeResponse200]:
    """ Send an SMS Sender's Code Again

     >**Required Scope(s):** sms-senders:create

    Texts a new code to the number of a request that is `awaiting_code`, when
    the last code expired, ran out of tries or was never sent. The new code
    replaces the old one, which no longer works. It lasts **30 minutes** and
    allows **five** tries. `codeExpiresAt` says when it expires.

    Codes for one request are at least a minute apart, and no more than
    **five** in 24 hours. Your account can send **20** sender codes in 24
    hours, and one number can be sent **ten**. Past a limit the call answers
    `429` with `Retry-After`, and nothing is sent.

    The call answers `503` when the text could not be sent. No code is active
    then, and `codeExpiresAt` is null. Try again after a minute.

    A request that is not `awaiting_code` answers `409`. A key limited to one
    end user reaches only that end user's own requests. Any other request
    answers `404`, as a missing one does.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendSmsSenderCodeResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | SendSmsSenderCodeResponse200 | None:
    """ Send an SMS Sender's Code Again

     >**Required Scope(s):** sms-senders:create

    Texts a new code to the number of a request that is `awaiting_code`, when
    the last code expired, ran out of tries or was never sent. The new code
    replaces the old one, which no longer works. It lasts **30 minutes** and
    allows **five** tries. `codeExpiresAt` says when it expires.

    Codes for one request are at least a minute apart, and no more than
    **five** in 24 hours. Your account can send **20** sender codes in 24
    hours, and one number can be sent **ten**. Past a limit the call answers
    `429` with `Retry-After`, and nothing is sent.

    The call answers `503` when the text could not be sent. No code is active
    then, and `codeExpiresAt` is null. Try again after a minute.

    A request that is not `awaiting_code` answers `409`. A key limited to one
    end user reaches only that end user's own requests. Any other request
    answers `404`, as a missing one does.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendSmsSenderCodeResponse200
     """


    return sync_detailed(
        id=id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SendSmsSenderCodeResponse200]:
    """ Send an SMS Sender's Code Again

     >**Required Scope(s):** sms-senders:create

    Texts a new code to the number of a request that is `awaiting_code`, when
    the last code expired, ran out of tries or was never sent. The new code
    replaces the old one, which no longer works. It lasts **30 minutes** and
    allows **five** tries. `codeExpiresAt` says when it expires.

    Codes for one request are at least a minute apart, and no more than
    **five** in 24 hours. Your account can send **20** sender codes in 24
    hours, and one number can be sent **ten**. Past a limit the call answers
    `429` with `Retry-After`, and nothing is sent.

    The call answers `503` when the text could not be sent. No code is active
    then, and `codeExpiresAt` is null. Try again after a minute.

    A request that is not `awaiting_code` answers `409`. A key limited to one
    end user reaches only that end user's own requests. Any other request
    answers `404`, as a missing one does.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendSmsSenderCodeResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | SendSmsSenderCodeResponse200 | None:
    """ Send an SMS Sender's Code Again

     >**Required Scope(s):** sms-senders:create

    Texts a new code to the number of a request that is `awaiting_code`, when
    the last code expired, ran out of tries or was never sent. The new code
    replaces the old one, which no longer works. It lasts **30 minutes** and
    allows **five** tries. `codeExpiresAt` says when it expires.

    Codes for one request are at least a minute apart, and no more than
    **five** in 24 hours. Your account can send **20** sender codes in 24
    hours, and one number can be sent **ten**. Past a limit the call answers
    `429` with `Retry-After`, and nothing is sent.

    The call answers `503` when the text could not be sent. No code is active
    then, and `codeExpiresAt` is null. Try again after a minute.

    A request that is not `awaiting_code` answers `409`. A key limited to one
    end user reaches only that end user's own requests. Any other request
    answers `404`, as a missing one does.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendSmsSenderCodeResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
