from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.suspend_unwelcome_case_sender_response_200 import SuspendUnwelcomeCaseSenderResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    case_id: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/unwelcome-cases/{case_id}/suspend-sender".format(case_id=quote(str(case_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SuspendUnwelcomeCaseSenderResponse200 | None:
    if response.status_code == 200:
        response_200 = SuspendUnwelcomeCaseSenderResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SuspendUnwelcomeCaseSenderResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    case_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SuspendUnwelcomeCaseSenderResponse200]:
    """ Suspend a Case's Sender

     >**Required Scope(s):** safety:update

    Suspends the sender, who must be one of your end users, for unwelcome
    communications. Their `reasonType` is then `unwelcomeCommunications`. It
    answers `409` until both warnings have gone, or the one warning in a
    family violence case. Send the `suspension` letter next.

    Restore them with `POST /end-users/{endUser}/reactivate`.

    Args:
        case_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SuspendUnwelcomeCaseSenderResponse200]
     """


    kwargs = _get_kwargs(
        case_id=case_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    case_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | SuspendUnwelcomeCaseSenderResponse200 | None:
    """ Suspend a Case's Sender

     >**Required Scope(s):** safety:update

    Suspends the sender, who must be one of your end users, for unwelcome
    communications. Their `reasonType` is then `unwelcomeCommunications`. It
    answers `409` until both warnings have gone, or the one warning in a
    family violence case. Send the `suspension` letter next.

    Restore them with `POST /end-users/{endUser}/reactivate`.

    Args:
        case_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SuspendUnwelcomeCaseSenderResponse200
     """


    return sync_detailed(
        case_id=case_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    case_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SuspendUnwelcomeCaseSenderResponse200]:
    """ Suspend a Case's Sender

     >**Required Scope(s):** safety:update

    Suspends the sender, who must be one of your end users, for unwelcome
    communications. Their `reasonType` is then `unwelcomeCommunications`. It
    answers `409` until both warnings have gone, or the one warning in a
    family violence case. Send the `suspension` letter next.

    Restore them with `POST /end-users/{endUser}/reactivate`.

    Args:
        case_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SuspendUnwelcomeCaseSenderResponse200]
     """


    kwargs = _get_kwargs(
        case_id=case_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    case_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | SuspendUnwelcomeCaseSenderResponse200 | None:
    """ Suspend a Case's Sender

     >**Required Scope(s):** safety:update

    Suspends the sender, who must be one of your end users, for unwelcome
    communications. Their `reasonType` is then `unwelcomeCommunications`. It
    answers `409` until both warnings have gone, or the one warning in a
    family violence case. Send the `suspension` letter next.

    Restore them with `POST /end-users/{endUser}/reactivate`.

    Args:
        case_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SuspendUnwelcomeCaseSenderResponse200
     """


    return (await asyncio_detailed(
        case_id=case_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
