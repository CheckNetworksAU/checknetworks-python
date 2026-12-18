from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.opticomm_change_request import OpticommChangeRequest
from typing import cast



def _get_kwargs(
    ocr_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/opticomm/outage/change-request/{ocr_id}".format(ocr_id=quote(str(ocr_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | OpticommChangeRequest | None:
    if response.status_code == 200:
        response_200 = OpticommChangeRequest.from_dict(response.json())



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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | OpticommChangeRequest]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ocr_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | OpticommChangeRequest]:
    """ Return Planned Outage (Change Request) Details

     >**Required Scope(s):** data:read

    Returns the detail of a planned outage. We read it live from the
    carrier and return the carrier's `ChangeRequest` document as it is. We
    return it only when the outage affects one of your services, and its
    `oacIds` name only your own. An outage touching none of your services
    answers 404, the same as an unknown reference.

    Args:
        ocr_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OpticommChangeRequest]
     """


    kwargs = _get_kwargs(
        ocr_id=ocr_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ocr_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | OpticommChangeRequest | None:
    """ Return Planned Outage (Change Request) Details

     >**Required Scope(s):** data:read

    Returns the detail of a planned outage. We read it live from the
    carrier and return the carrier's `ChangeRequest` document as it is. We
    return it only when the outage affects one of your services, and its
    `oacIds` name only your own. An outage touching none of your services
    answers 404, the same as an unknown reference.

    Args:
        ocr_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OpticommChangeRequest
     """


    return sync_detailed(
        ocr_id=ocr_id,
client=client,

    ).parsed

async def asyncio_detailed(
    ocr_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | OpticommChangeRequest]:
    """ Return Planned Outage (Change Request) Details

     >**Required Scope(s):** data:read

    Returns the detail of a planned outage. We read it live from the
    carrier and return the carrier's `ChangeRequest` document as it is. We
    return it only when the outage affects one of your services, and its
    `oacIds` name only your own. An outage touching none of your services
    answers 404, the same as an unknown reference.

    Args:
        ocr_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OpticommChangeRequest]
     """


    kwargs = _get_kwargs(
        ocr_id=ocr_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ocr_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | OpticommChangeRequest | None:
    """ Return Planned Outage (Change Request) Details

     >**Required Scope(s):** data:read

    Returns the detail of a planned outage. We read it live from the
    carrier and return the carrier's `ChangeRequest` document as it is. We
    return it only when the outage affects one of your services, and its
    `oacIds` name only your own. An outage touching none of your services
    answers 404, the same as an unknown reference.

    Args:
        ocr_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OpticommChangeRequest
     """


    return (await asyncio_detailed(
        ocr_id=ocr_id,
client=client,

    )).parsed
