from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.start_end_user_hardship_discussion_body import StartEndUserHardshipDiscussionBody
from ...models.start_end_user_hardship_discussion_response_201 import StartEndUserHardshipDiscussionResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: StartEndUserHardshipDiscussionBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/hardship/discussion".format(end_user=quote(str(end_user), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | StartEndUserHardshipDiscussionResponse201 | None:
    if response.status_code == 201:
        response_201 = StartEndUserHardshipDiscussionResponse201.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | StartEndUserHardshipDiscussionResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: StartEndUserHardshipDiscussionBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | StartEndUserHardshipDiscussionResponse201]:
    """ Mark an End User as In Discussion

     >**Required Scope(s):** retail-cases:update

    Records that you are discussing financial hardship options with the end
    user, before they apply. While it is open they get no payment reminders
    and you can't suspend them. We send them nothing, and automatic payments
    carry on.

    It ends when a hardship case is opened for them, or when you close it. A
    second one while one is open answers `409`, and so does one for an end
    user who already has a hardship case.

    **Your obligations.** The Telecommunications (Financial Hardship)
    Industry Standard 2024 says you must not take credit management action
    while an end user is discussing their options with you. You are
    responsible for meeting it.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (StartEndUserHardshipDiscussionBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StartEndUserHardshipDiscussionResponse201]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: StartEndUserHardshipDiscussionBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | StartEndUserHardshipDiscussionResponse201 | None:
    """ Mark an End User as In Discussion

     >**Required Scope(s):** retail-cases:update

    Records that you are discussing financial hardship options with the end
    user, before they apply. While it is open they get no payment reminders
    and you can't suspend them. We send them nothing, and automatic payments
    carry on.

    It ends when a hardship case is opened for them, or when you close it. A
    second one while one is open answers `409`, and so does one for an end
    user who already has a hardship case.

    **Your obligations.** The Telecommunications (Financial Hardship)
    Industry Standard 2024 says you must not take credit management action
    while an end user is discussing their options with you. You are
    responsible for meeting it.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (StartEndUserHardshipDiscussionBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StartEndUserHardshipDiscussionResponse201
     """


    return sync_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: StartEndUserHardshipDiscussionBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | StartEndUserHardshipDiscussionResponse201]:
    """ Mark an End User as In Discussion

     >**Required Scope(s):** retail-cases:update

    Records that you are discussing financial hardship options with the end
    user, before they apply. While it is open they get no payment reminders
    and you can't suspend them. We send them nothing, and automatic payments
    carry on.

    It ends when a hardship case is opened for them, or when you close it. A
    second one while one is open answers `409`, and so does one for an end
    user who already has a hardship case.

    **Your obligations.** The Telecommunications (Financial Hardship)
    Industry Standard 2024 says you must not take credit management action
    while an end user is discussing their options with you. You are
    responsible for meeting it.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (StartEndUserHardshipDiscussionBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StartEndUserHardshipDiscussionResponse201]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: StartEndUserHardshipDiscussionBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | StartEndUserHardshipDiscussionResponse201 | None:
    """ Mark an End User as In Discussion

     >**Required Scope(s):** retail-cases:update

    Records that you are discussing financial hardship options with the end
    user, before they apply. While it is open they get no payment reminders
    and you can't suspend them. We send them nothing, and automatic payments
    carry on.

    It ends when a hardship case is opened for them, or when you close it. A
    second one while one is open answers `409`, and so does one for an end
    user who already has a hardship case.

    **Your obligations.** The Telecommunications (Financial Hardship)
    Industry Standard 2024 says you must not take credit management action
    while an end user is discussing their options with you. You are
    responsible for meeting it.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (StartEndUserHardshipDiscussionBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StartEndUserHardshipDiscussionResponse201
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
