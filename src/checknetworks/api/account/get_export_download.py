from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from typing import cast
from uuid import UUID



def _get_kwargs(
    export_id: UUID,
    *,
    expires: int,
    signature: str,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["expires"] = expires

    params["signature"] = signature


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/exports/{export_id}/download".format(export_id=quote(str(export_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | str | None:
    if response.status_code == 200:
        response_200 = response.text
        return response_200

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())



        return response_410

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | str]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    export_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    expires: int,
    signature: str,

) -> Response[Error | str]:
    """ Download an Export

     The file of a ready export, through the signed `downloadUrl` that
    `GET /exports/{exportId}` gives you. It needs no token. The signature is
    the authority, and it lasts one hour. An expired or altered link answers
    `403`, so read the export again for a new one. A file past its 91 days
    answers `410`.

    Args:
        export_id (UUID):
        expires (int):
        signature (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
     """


    kwargs = _get_kwargs(
        export_id=export_id,
expires=expires,
signature=signature,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    export_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    expires: int,
    signature: str,

) -> Error | str | None:
    """ Download an Export

     The file of a ready export, through the signed `downloadUrl` that
    `GET /exports/{exportId}` gives you. It needs no token. The signature is
    the authority, and it lasts one hour. An expired or altered link answers
    `403`, so read the export again for a new one. A file past its 91 days
    answers `410`.

    Args:
        export_id (UUID):
        expires (int):
        signature (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
     """


    return sync_detailed(
        export_id=export_id,
client=client,
expires=expires,
signature=signature,

    ).parsed

async def asyncio_detailed(
    export_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    expires: int,
    signature: str,

) -> Response[Error | str]:
    """ Download an Export

     The file of a ready export, through the signed `downloadUrl` that
    `GET /exports/{exportId}` gives you. It needs no token. The signature is
    the authority, and it lasts one hour. An expired or altered link answers
    `403`, so read the export again for a new one. A file past its 91 days
    answers `410`.

    Args:
        export_id (UUID):
        expires (int):
        signature (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
     """


    kwargs = _get_kwargs(
        export_id=export_id,
expires=expires,
signature=signature,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    export_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    expires: int,
    signature: str,

) -> Error | str | None:
    """ Download an Export

     The file of a ready export, through the signed `downloadUrl` that
    `GET /exports/{exportId}` gives you. It needs no token. The signature is
    the authority, and it lasts one hour. An expired or altered link answers
    `403`, so read the export again for a new one. A file past its 91 days
    answers `410`.

    Args:
        export_id (UUID):
        expires (int):
        signature (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
     """


    return (await asyncio_detailed(
        export_id=export_id,
client=client,
expires=expires,
signature=signature,

    )).parsed
