from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_degradation_response_200 import GetDegradationResponse200
from typing import cast



def _get_kwargs(
    reference: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/degradations/{reference}".format(reference=quote(str(reference), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDegradationResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDegradationResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDegradationResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    reference: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDegradationResponse200]:
    """ Get a Degradation at your POIs

     >**Required Scope(s):** data:read

    One Potential Service Degradation, open or resolved, in the same shape
    as each item of `GET /degradations`, with `updates`, each notice as we
    sent it. The `url` of every `degradation.*` webhook event points here.
    One `GET /degradations` would not list you, such as one at no point of
    interconnect where you have a live data service or one resolved more
    than 30 days ago, answers `404`, as an unknown reference does.

    Args:
        reference (str):  Example: SD-3KQ7ZP.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDegradationResponse200]
     """


    kwargs = _get_kwargs(
        reference=reference,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    reference: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetDegradationResponse200 | None:
    """ Get a Degradation at your POIs

     >**Required Scope(s):** data:read

    One Potential Service Degradation, open or resolved, in the same shape
    as each item of `GET /degradations`, with `updates`, each notice as we
    sent it. The `url` of every `degradation.*` webhook event points here.
    One `GET /degradations` would not list you, such as one at no point of
    interconnect where you have a live data service or one resolved more
    than 30 days ago, answers `404`, as an unknown reference does.

    Args:
        reference (str):  Example: SD-3KQ7ZP.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDegradationResponse200
     """


    return sync_detailed(
        reference=reference,
client=client,

    ).parsed

async def asyncio_detailed(
    reference: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDegradationResponse200]:
    """ Get a Degradation at your POIs

     >**Required Scope(s):** data:read

    One Potential Service Degradation, open or resolved, in the same shape
    as each item of `GET /degradations`, with `updates`, each notice as we
    sent it. The `url` of every `degradation.*` webhook event points here.
    One `GET /degradations` would not list you, such as one at no point of
    interconnect where you have a live data service or one resolved more
    than 30 days ago, answers `404`, as an unknown reference does.

    Args:
        reference (str):  Example: SD-3KQ7ZP.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDegradationResponse200]
     """


    kwargs = _get_kwargs(
        reference=reference,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    reference: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetDegradationResponse200 | None:
    """ Get a Degradation at your POIs

     >**Required Scope(s):** data:read

    One Potential Service Degradation, open or resolved, in the same shape
    as each item of `GET /degradations`, with `updates`, each notice as we
    sent it. The `url` of every `degradation.*` webhook event points here.
    One `GET /degradations` would not list you, such as one at no point of
    interconnect where you have a live data service or one resolved more
    than 30 days ago, answers `404`, as an unknown reference does.

    Args:
        reference (str):  Example: SD-3KQ7ZP.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDegradationResponse200
     """


    return (await asyncio_detailed(
        reference=reference,
client=client,

    )).parsed
