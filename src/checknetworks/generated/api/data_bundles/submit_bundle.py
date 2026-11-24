from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.submit_bundle_response_202 import SubmitBundleResponse202
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    idempotency_key: str,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/bundles/{id}/submit".format(id=quote(str(id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | SubmitBundleResponse202 | None:
    if response.status_code == 202:
        response_202 = SubmitBundleResponse202.from_dict(response.json())



        return response_202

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | SubmitBundleResponse202]:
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
    idempotency_key: str,

) -> Response[Error | SubmitBundleResponse202]:
    """ Submit a bundle

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Submit the bundle, as the portal's Submit All: every item that is ready
    is sent now, each on its own, and the items that wait are sent as the
    items above them complete. Read the bundle to follow each item. Sent
    again, it sends anything added or made ready since.

    A bundle with nothing ready to send, or one that has finished, is a
    `409`. Its data orders go to the carrier, so the `Idempotency-Key` is
    required and the call counts against the write limit.

    Args:
        id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SubmitBundleResponse202]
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
    idempotency_key: str,

) -> Error | SubmitBundleResponse202 | None:
    """ Submit a bundle

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Submit the bundle, as the portal's Submit All: every item that is ready
    is sent now, each on its own, and the items that wait are sent as the
    items above them complete. Read the bundle to follow each item. Sent
    again, it sends anything added or made ready since.

    A bundle with nothing ready to send, or one that has finished, is a
    `409`. Its data orders go to the carrier, so the `Idempotency-Key` is
    required and the call counts against the write limit.

    Args:
        id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SubmitBundleResponse202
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
    idempotency_key: str,

) -> Response[Error | SubmitBundleResponse202]:
    """ Submit a bundle

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Submit the bundle, as the portal's Submit All: every item that is ready
    is sent now, each on its own, and the items that wait are sent as the
    items above them complete. Read the bundle to follow each item. Sent
    again, it sends anything added or made ready since.

    A bundle with nothing ready to send, or one that has finished, is a
    `409`. Its data orders go to the carrier, so the `Idempotency-Key` is
    required and the call counts against the write limit.

    Args:
        id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SubmitBundleResponse202]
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
    idempotency_key: str,

) -> Error | SubmitBundleResponse202 | None:
    """ Submit a bundle

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Submit the bundle, as the portal's Submit All: every item that is ready
    is sent now, each on its own, and the items that wait are sent as the
    items above them complete. Read the bundle to follow each item. Sent
    again, it sends anything added or made ready since.

    A bundle with nothing ready to send, or one that has finished, is a
    `409`. Its data orders go to the carrier, so the `Idempotency-Key` is
    required and the call counts against the write limit.

    Args:
        id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SubmitBundleResponse202
     """


    return (await asyncio_detailed(
        id=id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
