from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.reactivate_end_user_response_200 import ReactivateEndUserResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/reactivate".format(end_user=quote(str(end_user), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ReactivateEndUserResponse200 | None:
    if response.status_code == 200:
        response_200 = ReactivateEndUserResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ReactivateEndUserResponse200]:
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
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ReactivateEndUserResponse200]:
    """ Reactivate an End User

     >**Required Scope(s):** end-users:update

    Lifts a suspension you placed. It restores only what the suspension cut
    off. A suspension Check Networks placed answers 409 until we lift it. An
    end user that is not suspended comes back as it stands.

    Args:
        end_user (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReactivateEndUserResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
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
    idempotency_key: str | Unset = UNSET,

) -> Error | ReactivateEndUserResponse200 | None:
    """ Reactivate an End User

     >**Required Scope(s):** end-users:update

    Lifts a suspension you placed. It restores only what the suspension cut
    off. A suspension Check Networks placed answers 409 until we lift it. An
    end user that is not suspended comes back as it stands.

    Args:
        end_user (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReactivateEndUserResponse200
     """


    return sync_detailed(
        end_user=end_user,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ReactivateEndUserResponse200]:
    """ Reactivate an End User

     >**Required Scope(s):** end-users:update

    Lifts a suspension you placed. It restores only what the suspension cut
    off. A suspension Check Networks placed answers 409 until we lift it. An
    end user that is not suspended comes back as it stands.

    Args:
        end_user (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReactivateEndUserResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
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
    idempotency_key: str | Unset = UNSET,

) -> Error | ReactivateEndUserResponse200 | None:
    """ Reactivate an End User

     >**Required Scope(s):** end-users:update

    Lifts a suspension you placed. It restores only what the suspension cut
    off. A suspension Check Networks placed answers 409 until we lift it. An
    end user that is not suspended comes back as it stands.

    Args:
        end_user (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReactivateEndUserResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
idempotency_key=idempotency_key,

    )).parsed
