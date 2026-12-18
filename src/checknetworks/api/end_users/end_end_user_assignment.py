from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.end_end_user_assignment_response_200 import EndEndUserAssignmentResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    assignment_id: UUID,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/end-users/{end_user}/services/{assignment_id}".format(end_user=quote(str(end_user), safe=""),assignment_id=quote(str(assignment_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> EndEndUserAssignmentResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = EndEndUserAssignmentResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[EndEndUserAssignmentResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    assignment_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[EndEndUserAssignmentResponse200 | Error]:
    """ End a Billed Assignment

     >**Required Scope(s):** end-users:update

    Ends the assignment today. The end user is billed for it to the end of
    today, on your calendar, and not after. The service itself is not
    cancelled. An assignment that already ended, today or before, keeps its
    end date, so calling this again changes nothing.

    It works only for an account that bills its end users. Otherwise it
    answers 404. An assignment of another end user answers 404 too.

    Args:
        end_user (str):
        assignment_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EndEndUserAssignmentResponse200 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
assignment_id=assignment_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    assignment_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> EndEndUserAssignmentResponse200 | Error | None:
    """ End a Billed Assignment

     >**Required Scope(s):** end-users:update

    Ends the assignment today. The end user is billed for it to the end of
    today, on your calendar, and not after. The service itself is not
    cancelled. An assignment that already ended, today or before, keeps its
    end date, so calling this again changes nothing.

    It works only for an account that bills its end users. Otherwise it
    answers 404. An assignment of another end user answers 404 too.

    Args:
        end_user (str):
        assignment_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EndEndUserAssignmentResponse200 | Error
     """


    return sync_detailed(
        end_user=end_user,
assignment_id=assignment_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    assignment_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[EndEndUserAssignmentResponse200 | Error]:
    """ End a Billed Assignment

     >**Required Scope(s):** end-users:update

    Ends the assignment today. The end user is billed for it to the end of
    today, on your calendar, and not after. The service itself is not
    cancelled. An assignment that already ended, today or before, keeps its
    end date, so calling this again changes nothing.

    It works only for an account that bills its end users. Otherwise it
    answers 404. An assignment of another end user answers 404 too.

    Args:
        end_user (str):
        assignment_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EndEndUserAssignmentResponse200 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
assignment_id=assignment_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    assignment_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> EndEndUserAssignmentResponse200 | Error | None:
    """ End a Billed Assignment

     >**Required Scope(s):** end-users:update

    Ends the assignment today. The end user is billed for it to the end of
    today, on your calendar, and not after. The service itself is not
    cancelled. An assignment that already ended, today or before, keeps its
    end date, so calling this again changes nothing.

    It works only for an account that bills its end users. Otherwise it
    answers 404. An assignment of another end user answers 404 too.

    Args:
        end_user (str):
        assignment_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EndEndUserAssignmentResponse200 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
assignment_id=assignment_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
