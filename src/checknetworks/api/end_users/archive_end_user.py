from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.archive_end_user_response_200 import ArchiveEndUserResponse200
from ...models.archive_end_user_response_409 import ArchiveEndUserResponse409
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    end_user_requested: bool | Unset = False,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    params["endUserRequested"] = end_user_requested


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/archive".format(end_user=quote(str(end_user), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ArchiveEndUserResponse200 | ArchiveEndUserResponse409 | Error | None:
    if response.status_code == 200:
        response_200 = ArchiveEndUserResponse200.from_dict(response.json())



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
        response_409 = ArchiveEndUserResponse409.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[ArchiveEndUserResponse200 | ArchiveEndUserResponse409 | Error]:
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
    end_user_requested: bool | Unset = False,
    idempotency_key: str | Unset = UNSET,

) -> Response[ArchiveEndUserResponse200 | ArchiveEndUserResponse409 | Error]:
    """ Archive an End User

     >**Required Scope(s):** end-users:update

    Archives a former end user. Their history stays, and their sign-in to
    the end-user portal is closed. You can archive only when nothing is
    live or owed. A live service, an open order, or a balance either way
    answers 409, with each reason in `error.blockers`. So does an end user
    who can be archived right now only if they asked for it: send
    `endUserRequested=true` when they did. A suspension Check Networks
    placed also answers 409.

    Args:
        end_user (str):
        end_user_requested (bool | Unset):  Default: False.
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ArchiveEndUserResponse200 | ArchiveEndUserResponse409 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
end_user_requested=end_user_requested,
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
    end_user_requested: bool | Unset = False,
    idempotency_key: str | Unset = UNSET,

) -> ArchiveEndUserResponse200 | ArchiveEndUserResponse409 | Error | None:
    """ Archive an End User

     >**Required Scope(s):** end-users:update

    Archives a former end user. Their history stays, and their sign-in to
    the end-user portal is closed. You can archive only when nothing is
    live or owed. A live service, an open order, or a balance either way
    answers 409, with each reason in `error.blockers`. So does an end user
    who can be archived right now only if they asked for it: send
    `endUserRequested=true` when they did. A suspension Check Networks
    placed also answers 409.

    Args:
        end_user (str):
        end_user_requested (bool | Unset):  Default: False.
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ArchiveEndUserResponse200 | ArchiveEndUserResponse409 | Error
     """


    return sync_detailed(
        end_user=end_user,
client=client,
end_user_requested=end_user_requested,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    end_user_requested: bool | Unset = False,
    idempotency_key: str | Unset = UNSET,

) -> Response[ArchiveEndUserResponse200 | ArchiveEndUserResponse409 | Error]:
    """ Archive an End User

     >**Required Scope(s):** end-users:update

    Archives a former end user. Their history stays, and their sign-in to
    the end-user portal is closed. You can archive only when nothing is
    live or owed. A live service, an open order, or a balance either way
    answers 409, with each reason in `error.blockers`. So does an end user
    who can be archived right now only if they asked for it: send
    `endUserRequested=true` when they did. A suspension Check Networks
    placed also answers 409.

    Args:
        end_user (str):
        end_user_requested (bool | Unset):  Default: False.
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ArchiveEndUserResponse200 | ArchiveEndUserResponse409 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
end_user_requested=end_user_requested,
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
    end_user_requested: bool | Unset = False,
    idempotency_key: str | Unset = UNSET,

) -> ArchiveEndUserResponse200 | ArchiveEndUserResponse409 | Error | None:
    """ Archive an End User

     >**Required Scope(s):** end-users:update

    Archives a former end user. Their history stays, and their sign-in to
    the end-user portal is closed. You can archive only when nothing is
    live or owed. A live service, an open order, or a balance either way
    answers 409, with each reason in `error.blockers`. So does an end user
    who can be archived right now only if they asked for it: send
    `endUserRequested=true` when they did. A suspension Check Networks
    placed also answers 409.

    Args:
        end_user (str):
        end_user_requested (bool | Unset):  Default: False.
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ArchiveEndUserResponse200 | ArchiveEndUserResponse409 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
end_user_requested=end_user_requested,
idempotency_key=idempotency_key,

    )).parsed
