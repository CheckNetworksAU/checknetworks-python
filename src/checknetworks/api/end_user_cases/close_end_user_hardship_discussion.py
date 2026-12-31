from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.close_end_user_hardship_discussion_body import CloseEndUserHardshipDiscussionBody
from ...models.close_end_user_hardship_discussion_response_200 import CloseEndUserHardshipDiscussionResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: CloseEndUserHardshipDiscussionBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/hardship/discussion/close".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CloseEndUserHardshipDiscussionResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = CloseEndUserHardshipDiscussionResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CloseEndUserHardshipDiscussionResponse200 | Error]:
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
    body: CloseEndUserHardshipDiscussionBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CloseEndUserHardshipDiscussionResponse200 | Error]:
    """ Close a Hardship Discussion

     >**Required Scope(s):** retail-cases:update

    Ends the open discussion with a note and no hardship case. Payment
    reminders start again, and you can suspend the end user. We send them
    nothing. The call answers `409` when no discussion is open.

    If they are applying for help, open a hardship case instead. That ends
    the discussion for you.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CloseEndUserHardshipDiscussionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CloseEndUserHardshipDiscussionResponse200 | Error]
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
    body: CloseEndUserHardshipDiscussionBody,
    idempotency_key: str | Unset = UNSET,

) -> CloseEndUserHardshipDiscussionResponse200 | Error | None:
    """ Close a Hardship Discussion

     >**Required Scope(s):** retail-cases:update

    Ends the open discussion with a note and no hardship case. Payment
    reminders start again, and you can suspend the end user. We send them
    nothing. The call answers `409` when no discussion is open.

    If they are applying for help, open a hardship case instead. That ends
    the discussion for you.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CloseEndUserHardshipDiscussionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CloseEndUserHardshipDiscussionResponse200 | Error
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
    body: CloseEndUserHardshipDiscussionBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CloseEndUserHardshipDiscussionResponse200 | Error]:
    """ Close a Hardship Discussion

     >**Required Scope(s):** retail-cases:update

    Ends the open discussion with a note and no hardship case. Payment
    reminders start again, and you can suspend the end user. We send them
    nothing. The call answers `409` when no discussion is open.

    If they are applying for help, open a hardship case instead. That ends
    the discussion for you.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CloseEndUserHardshipDiscussionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CloseEndUserHardshipDiscussionResponse200 | Error]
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
    body: CloseEndUserHardshipDiscussionBody,
    idempotency_key: str | Unset = UNSET,

) -> CloseEndUserHardshipDiscussionResponse200 | Error | None:
    """ Close a Hardship Discussion

     >**Required Scope(s):** retail-cases:update

    Ends the open discussion with a note and no hardship case. Payment
    reminders start again, and you can suspend the end user. We send them
    nothing. The call answers `409` when no discussion is open.

    If they are applying for help, open a hardship case instead. That ends
    the discussion for you.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CloseEndUserHardshipDiscussionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CloseEndUserHardshipDiscussionResponse200 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
