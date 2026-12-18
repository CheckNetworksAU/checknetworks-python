from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.keep_bundle_drafts_response_200 import KeepBundleDraftsResponse200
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
        "url": "/bundles/{id}/keep".format(id=quote(str(id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | KeepBundleDraftsResponse200 | None:
    if response.status_code == 200:
        response_200 = KeepBundleDraftsResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | KeepBundleDraftsResponse200]:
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

) -> Response[Error | KeepBundleDraftsResponse200]:
    """ Keep a bundle's drafts

     >**Required Scope(s):** data:update

    We remove a draft data order that has not been checked out on its
    `draftRemoval.removesAt`, 30 days after it was made. Keep gives every
    draft in the bundle that can still be kept another 30 days, but never
    more than 90 days from when it was made.

    Each draft's `draftRemoval.keepLimit` is the latest date Keep can take it
    to. `canKeep` says whether Keep would move it. Nothing goes to the
    carrier.

    We never remove a delayed order, an order the carrier already has, or a
    draft that has been checked out. They show no `draftRemoval`.

    A bundle none of whose drafts can be kept any longer, or one that has
    finished, answers `409`.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | KeepBundleDraftsResponse200]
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

) -> Error | KeepBundleDraftsResponse200 | None:
    """ Keep a bundle's drafts

     >**Required Scope(s):** data:update

    We remove a draft data order that has not been checked out on its
    `draftRemoval.removesAt`, 30 days after it was made. Keep gives every
    draft in the bundle that can still be kept another 30 days, but never
    more than 90 days from when it was made.

    Each draft's `draftRemoval.keepLimit` is the latest date Keep can take it
    to. `canKeep` says whether Keep would move it. Nothing goes to the
    carrier.

    We never remove a delayed order, an order the carrier already has, or a
    draft that has been checked out. They show no `draftRemoval`.

    A bundle none of whose drafts can be kept any longer, or one that has
    finished, answers `409`.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | KeepBundleDraftsResponse200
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

) -> Response[Error | KeepBundleDraftsResponse200]:
    """ Keep a bundle's drafts

     >**Required Scope(s):** data:update

    We remove a draft data order that has not been checked out on its
    `draftRemoval.removesAt`, 30 days after it was made. Keep gives every
    draft in the bundle that can still be kept another 30 days, but never
    more than 90 days from when it was made.

    Each draft's `draftRemoval.keepLimit` is the latest date Keep can take it
    to. `canKeep` says whether Keep would move it. Nothing goes to the
    carrier.

    We never remove a delayed order, an order the carrier already has, or a
    draft that has been checked out. They show no `draftRemoval`.

    A bundle none of whose drafts can be kept any longer, or one that has
    finished, answers `409`.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | KeepBundleDraftsResponse200]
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

) -> Error | KeepBundleDraftsResponse200 | None:
    """ Keep a bundle's drafts

     >**Required Scope(s):** data:update

    We remove a draft data order that has not been checked out on its
    `draftRemoval.removesAt`, 30 days after it was made. Keep gives every
    draft in the bundle that can still be kept another 30 days, but never
    more than 90 days from when it was made.

    Each draft's `draftRemoval.keepLimit` is the latest date Keep can take it
    to. `canKeep` says whether Keep would move it. Nothing goes to the
    carrier.

    We never remove a delayed order, an order the carrier already has, or a
    draft that has been checked out. They show no `draftRemoval`.

    A bundle none of whose drafts can be kept any longer, or one that has
    finished, answers `409`.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | KeepBundleDraftsResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
