from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_bundle_send_time_response_200 import DeleteBundleSendTimeResponse200
from ...models.error import Error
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
        "method": "delete",
        "url": "/bundles/{id}/send-time".format(id=quote(str(id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DeleteBundleSendTimeResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = DeleteBundleSendTimeResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[DeleteBundleSendTimeResponse200 | Error]:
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

) -> Response[DeleteBundleSendTimeResponse200 | Error]:
    """ Cancel a bundle's send time

     >**Required Scope(s):** data:delete

    The bundle goes back to how it was before its submit. Every order it
    holds for later goes back to being a draft in the bundle, and its number
    orders and trunk stay drafts. Nothing has been sent, so there is no
    charge. The drafts stay in the bundle until you submit them again or
    remove them. An order already sent is left as it is.

    A bundle holding nothing for a later time answers `409`.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteBundleSendTimeResponse200 | Error]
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

) -> DeleteBundleSendTimeResponse200 | Error | None:
    """ Cancel a bundle's send time

     >**Required Scope(s):** data:delete

    The bundle goes back to how it was before its submit. Every order it
    holds for later goes back to being a draft in the bundle, and its number
    orders and trunk stay drafts. Nothing has been sent, so there is no
    charge. The drafts stay in the bundle until you submit them again or
    remove them. An order already sent is left as it is.

    A bundle holding nothing for a later time answers `409`.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteBundleSendTimeResponse200 | Error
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

) -> Response[DeleteBundleSendTimeResponse200 | Error]:
    """ Cancel a bundle's send time

     >**Required Scope(s):** data:delete

    The bundle goes back to how it was before its submit. Every order it
    holds for later goes back to being a draft in the bundle, and its number
    orders and trunk stay drafts. Nothing has been sent, so there is no
    charge. The drafts stay in the bundle until you submit them again or
    remove them. An order already sent is left as it is.

    A bundle holding nothing for a later time answers `409`.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteBundleSendTimeResponse200 | Error]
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

) -> DeleteBundleSendTimeResponse200 | Error | None:
    """ Cancel a bundle's send time

     >**Required Scope(s):** data:delete

    The bundle goes back to how it was before its submit. Every order it
    holds for later goes back to being a draft in the bundle, and its number
    orders and trunk stay drafts. Nothing has been sent, so there is no
    charge. The drafts stay in the bundle until you submit them again or
    remove them. An order already sent is left as it is.

    A bundle holding nothing for a later time answers `409`.

    Args:
        id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteBundleSendTimeResponse200 | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
