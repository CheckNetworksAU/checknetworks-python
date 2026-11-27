from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.resource_planning import ResourcePlanning
from typing import cast



def _get_kwargs(
    loc_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/planning/{loc_id}".format(loc_id=quote(str(loc_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ResourcePlanning | None:
    if response.status_code == 200:
        response_200 = ResourcePlanning.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ResourcePlanning]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    loc_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | ResourcePlanning]:
    """ Change of Access Technology (COAT) Status

     >**Required Scope(s):** data:read

    Retrieve the Change of Access Technology (COAT) status for a location — the
    current access technology, planned technology flip and related planning data.
    nbn's resource planning record, as Kinetix returns it and without a
    `result` wrapper.

    Args:
        loc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResourcePlanning]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    loc_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | ResourcePlanning | None:
    """ Change of Access Technology (COAT) Status

     >**Required Scope(s):** data:read

    Retrieve the Change of Access Technology (COAT) status for a location — the
    current access technology, planned technology flip and related planning data.
    nbn's resource planning record, as Kinetix returns it and without a
    `result` wrapper.

    Args:
        loc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResourcePlanning
     """


    return sync_detailed(
        loc_id=loc_id,
client=client,

    ).parsed

async def asyncio_detailed(
    loc_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | ResourcePlanning]:
    """ Change of Access Technology (COAT) Status

     >**Required Scope(s):** data:read

    Retrieve the Change of Access Technology (COAT) status for a location — the
    current access technology, planned technology flip and related planning data.
    nbn's resource planning record, as Kinetix returns it and without a
    `result` wrapper.

    Args:
        loc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResourcePlanning]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    loc_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | ResourcePlanning | None:
    """ Change of Access Technology (COAT) Status

     >**Required Scope(s):** data:read

    Retrieve the Change of Access Technology (COAT) status for a location — the
    current access technology, planned technology flip and related planning data.
    nbn's resource planning record, as Kinetix returns it and without a
    `result` wrapper.

    Args:
        loc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResourcePlanning
     """


    return (await asyncio_detailed(
        loc_id=loc_id,
client=client,

    )).parsed
