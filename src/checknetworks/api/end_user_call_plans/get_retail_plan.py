from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_retail_plan_response_200 import GetRetailPlanResponse200
from typing import cast
from uuid import UUID



def _get_kwargs(
    plan_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/retail/plans/{plan_id}".format(plan_id=quote(str(plan_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetRetailPlanResponse200 | None:
    if response.status_code == 200:
        response_200 = GetRetailPlanResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetRetailPlanResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    plan_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetRetailPlanResponse200]:
    """ Get a Call Plan

     >**Required Scope(s):** retail:read

    Returns one of your own plans with its versions. `draftDrift` compares a
    draft made from a rate deck with the deck's current buy rates, as the
    portal's publish step does. It is null for any other plan. It is also null
    when nothing is below cost.

    Another account's plan, or a card that is not yours, answers `404`.

    Args:
        plan_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetRetailPlanResponse200]
     """


    kwargs = _get_kwargs(
        plan_id=plan_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    plan_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetRetailPlanResponse200 | None:
    """ Get a Call Plan

     >**Required Scope(s):** retail:read

    Returns one of your own plans with its versions. `draftDrift` compares a
    draft made from a rate deck with the deck's current buy rates, as the
    portal's publish step does. It is null for any other plan. It is also null
    when nothing is below cost.

    Another account's plan, or a card that is not yours, answers `404`.

    Args:
        plan_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetRetailPlanResponse200
     """


    return sync_detailed(
        plan_id=plan_id,
client=client,

    ).parsed

async def asyncio_detailed(
    plan_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetRetailPlanResponse200]:
    """ Get a Call Plan

     >**Required Scope(s):** retail:read

    Returns one of your own plans with its versions. `draftDrift` compares a
    draft made from a rate deck with the deck's current buy rates, as the
    portal's publish step does. It is null for any other plan. It is also null
    when nothing is below cost.

    Another account's plan, or a card that is not yours, answers `404`.

    Args:
        plan_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetRetailPlanResponse200]
     """


    kwargs = _get_kwargs(
        plan_id=plan_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    plan_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetRetailPlanResponse200 | None:
    """ Get a Call Plan

     >**Required Scope(s):** retail:read

    Returns one of your own plans with its versions. `draftDrift` compares a
    draft made from a rate deck with the deck's current buy rates, as the
    portal's publish step does. It is null for any other plan. It is also null
    when nothing is below cost.

    Another account's plan, or a card that is not yours, answers `404`.

    Args:
        plan_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetRetailPlanResponse200
     """


    return (await asyncio_detailed(
        plan_id=plan_id,
client=client,

    )).parsed
