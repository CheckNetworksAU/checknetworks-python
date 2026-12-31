from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_cdr_export_body import SetCdrExportBody
from ...models.set_cdr_export_cadence import check_set_cdr_export_cadence
from ...models.set_cdr_export_cadence import SetCdrExportCadence
from ...models.set_cdr_export_response_200 import SetCdrExportResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    cadence: SetCdrExportCadence,
    *,
    body: SetCdrExportBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/voice/cdrs/exports/{cadence}".format(cadence=quote(str(cadence), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SetCdrExportResponse200 | None:
    if response.status_code == 200:
        response_200 = SetCdrExportResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SetCdrExportResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    cadence: SetCdrExportCadence,
    *,
    client: AuthenticatedClient,
    body: SetCdrExportBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetCdrExportResponse200]:
    """ Turn a Scheduled Call Record Export On or Off

     >**Required Scope(s):** voice:update

    Turns the daily or monthly export on or off, as the portal's SFTP Access
    card does. We audit the change with the API key that made it. You manage
    the SFTP login itself in the portal only. An unknown cadence is a `404`.

    Send `brand` for the export of one brand's calls, in its own folder.

    Args:
        cadence (SetCdrExportCadence):
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (SetCdrExportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetCdrExportResponse200]
     """


    kwargs = _get_kwargs(
        cadence=cadence,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    cadence: SetCdrExportCadence,
    *,
    client: AuthenticatedClient,
    body: SetCdrExportBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetCdrExportResponse200 | None:
    """ Turn a Scheduled Call Record Export On or Off

     >**Required Scope(s):** voice:update

    Turns the daily or monthly export on or off, as the portal's SFTP Access
    card does. We audit the change with the API key that made it. You manage
    the SFTP login itself in the portal only. An unknown cadence is a `404`.

    Send `brand` for the export of one brand's calls, in its own folder.

    Args:
        cadence (SetCdrExportCadence):
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (SetCdrExportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetCdrExportResponse200
     """


    return sync_detailed(
        cadence=cadence,
client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    cadence: SetCdrExportCadence,
    *,
    client: AuthenticatedClient,
    body: SetCdrExportBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetCdrExportResponse200]:
    """ Turn a Scheduled Call Record Export On or Off

     >**Required Scope(s):** voice:update

    Turns the daily or monthly export on or off, as the portal's SFTP Access
    card does. We audit the change with the API key that made it. You manage
    the SFTP login itself in the portal only. An unknown cadence is a `404`.

    Send `brand` for the export of one brand's calls, in its own folder.

    Args:
        cadence (SetCdrExportCadence):
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (SetCdrExportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetCdrExportResponse200]
     """


    kwargs = _get_kwargs(
        cadence=cadence,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    cadence: SetCdrExportCadence,
    *,
    client: AuthenticatedClient,
    body: SetCdrExportBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetCdrExportResponse200 | None:
    """ Turn a Scheduled Call Record Export On or Off

     >**Required Scope(s):** voice:update

    Turns the daily or monthly export on or off, as the portal's SFTP Access
    card does. We audit the change with the API key that made it. You manage
    the SFTP login itself in the portal only. An unknown cadence is a `404`.

    Send `brand` for the export of one brand's calls, in its own folder.

    Args:
        cadence (SetCdrExportCadence):
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (SetCdrExportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetCdrExportResponse200
     """


    return (await asyncio_detailed(
        cadence=cadence,
client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
