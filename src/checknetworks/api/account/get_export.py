from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_export_response_200 import GetExportResponse200
from typing import cast
from uuid import UUID



def _get_kwargs(
    export_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/exports/{export_id}".format(export_id=quote(str(export_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetExportResponse200 | None:
    if response.status_code == 200:
        response_200 = GetExportResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetExportResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    export_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetExportResponse200]:
    """ Get an Export

     >**Required Scope(s):** the read scope of the export's type (`voice:read`, `sms:read`,
    `billing:read` or `data:read`)

    The export's state, row count and size. While it is `ready` and its file
    is kept (91 days), `downloadUrl` is a signed link to the file. The link is
    good for one hour. Each read gives a new one, so read the export again
    when a link has expired.

    Another account's export answers `404`, as an unknown id does. A key
    without the type's read scope gets `403`.

    Args:
        export_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetExportResponse200]
     """


    kwargs = _get_kwargs(
        export_id=export_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    export_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetExportResponse200 | None:
    """ Get an Export

     >**Required Scope(s):** the read scope of the export's type (`voice:read`, `sms:read`,
    `billing:read` or `data:read`)

    The export's state, row count and size. While it is `ready` and its file
    is kept (91 days), `downloadUrl` is a signed link to the file. The link is
    good for one hour. Each read gives a new one, so read the export again
    when a link has expired.

    Another account's export answers `404`, as an unknown id does. A key
    without the type's read scope gets `403`.

    Args:
        export_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetExportResponse200
     """


    return sync_detailed(
        export_id=export_id,
client=client,

    ).parsed

async def asyncio_detailed(
    export_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetExportResponse200]:
    """ Get an Export

     >**Required Scope(s):** the read scope of the export's type (`voice:read`, `sms:read`,
    `billing:read` or `data:read`)

    The export's state, row count and size. While it is `ready` and its file
    is kept (91 days), `downloadUrl` is a signed link to the file. The link is
    good for one hour. Each read gives a new one, so read the export again
    when a link has expired.

    Another account's export answers `404`, as an unknown id does. A key
    without the type's read scope gets `403`.

    Args:
        export_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetExportResponse200]
     """


    kwargs = _get_kwargs(
        export_id=export_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    export_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetExportResponse200 | None:
    """ Get an Export

     >**Required Scope(s):** the read scope of the export's type (`voice:read`, `sms:read`,
    `billing:read` or `data:read`)

    The export's state, row count and size. While it is `ready` and its file
    is kept (91 days), `downloadUrl` is a signed link to the file. The link is
    good for one hour. Each read gives a new one, so read the export again
    when a link has expired.

    Another account's export answers `404`, as an unknown id does. A key
    without the type's read scope gets `403`.

    Args:
        export_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetExportResponse200
     """


    return (await asyncio_detailed(
        export_id=export_id,
client=client,

    )).parsed
