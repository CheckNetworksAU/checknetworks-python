from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_colocation_visit_response_200 import GetColocationVisitResponse200
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    visit_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/colocation/services/{id}/visits/{visit_id}".format(id=quote(str(id), safe=""),visit_id=quote(str(visit_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetColocationVisitResponse200 | None:
    if response.status_code == 200:
        response_200 = GetColocationVisitResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetColocationVisitResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    visit_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetColocationVisitResponse200]:
    """ Get a colocation site visit

     >**Required Scope(s):** colocation:read

    One site visit and where we are with it.

    Another account's service, or a visit not on it, answers `404`.

    Args:
        id (UUID):
        visit_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetColocationVisitResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
visit_id=visit_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    visit_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetColocationVisitResponse200 | None:
    """ Get a colocation site visit

     >**Required Scope(s):** colocation:read

    One site visit and where we are with it.

    Another account's service, or a visit not on it, answers `404`.

    Args:
        id (UUID):
        visit_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetColocationVisitResponse200
     """


    return sync_detailed(
        id=id,
visit_id=visit_id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    visit_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetColocationVisitResponse200]:
    """ Get a colocation site visit

     >**Required Scope(s):** colocation:read

    One site visit and where we are with it.

    Another account's service, or a visit not on it, answers `404`.

    Args:
        id (UUID):
        visit_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetColocationVisitResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
visit_id=visit_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    visit_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetColocationVisitResponse200 | None:
    """ Get a colocation site visit

     >**Required Scope(s):** colocation:read

    One site visit and where we are with it.

    Another account's service, or a visit not on it, answers `404`.

    Args:
        id (UUID):
        visit_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetColocationVisitResponse200
     """


    return (await asyncio_detailed(
        id=id,
visit_id=visit_id,
client=client,

    )).parsed
