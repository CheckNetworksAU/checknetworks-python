from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_end_user_hardship_case_response_200 import GetEndUserHardshipCaseResponse200
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    case_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/end-users/{end_user}/hardship/{case_id}".format(end_user=quote(str(end_user), safe=""),case_id=quote(str(case_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetEndUserHardshipCaseResponse200 | None:
    if response.status_code == 200:
        response_200 = GetEndUserHardshipCaseResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetEndUserHardshipCaseResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    case_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetEndUserHardshipCaseResponse200]:
    """ Get a Hardship Case

     >**Required Scope(s):** retail-cases:read

    Returns one hardship case with its record: every offer, every contact you
    recorded, and a copy of each notice we sent the end user.

    A notice that is `failed` or `not_sent` did not reach them. Give it to
    them another way, and record the contact.

    **Your obligations.** A hardship case read or decided through the API
    carries the same obligations under the Telecommunications (Financial
    Hardship) Industry Standard 2024 as one in the portal. You are
    responsible for meeting them.

    Args:
        end_user (str):
        case_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEndUserHardshipCaseResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
case_id=case_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    case_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetEndUserHardshipCaseResponse200 | None:
    """ Get a Hardship Case

     >**Required Scope(s):** retail-cases:read

    Returns one hardship case with its record: every offer, every contact you
    recorded, and a copy of each notice we sent the end user.

    A notice that is `failed` or `not_sent` did not reach them. Give it to
    them another way, and record the contact.

    **Your obligations.** A hardship case read or decided through the API
    carries the same obligations under the Telecommunications (Financial
    Hardship) Industry Standard 2024 as one in the portal. You are
    responsible for meeting them.

    Args:
        end_user (str):
        case_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEndUserHardshipCaseResponse200
     """


    return sync_detailed(
        end_user=end_user,
case_id=case_id,
client=client,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    case_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetEndUserHardshipCaseResponse200]:
    """ Get a Hardship Case

     >**Required Scope(s):** retail-cases:read

    Returns one hardship case with its record: every offer, every contact you
    recorded, and a copy of each notice we sent the end user.

    A notice that is `failed` or `not_sent` did not reach them. Give it to
    them another way, and record the contact.

    **Your obligations.** A hardship case read or decided through the API
    carries the same obligations under the Telecommunications (Financial
    Hardship) Industry Standard 2024 as one in the portal. You are
    responsible for meeting them.

    Args:
        end_user (str):
        case_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEndUserHardshipCaseResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
case_id=case_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    case_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetEndUserHardshipCaseResponse200 | None:
    """ Get a Hardship Case

     >**Required Scope(s):** retail-cases:read

    Returns one hardship case with its record: every offer, every contact you
    recorded, and a copy of each notice we sent the end user.

    A notice that is `failed` or `not_sent` did not reach them. Give it to
    them another way, and record the contact.

    **Your obligations.** A hardship case read or decided through the API
    carries the same obligations under the Telecommunications (Financial
    Hardship) Industry Standard 2024 as one in the portal. You are
    responsible for meeting them.

    Args:
        end_user (str):
        case_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEndUserHardshipCaseResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
case_id=case_id,
client=client,

    )).parsed
