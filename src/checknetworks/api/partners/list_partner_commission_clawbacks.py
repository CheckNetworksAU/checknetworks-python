from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_partner_commission_clawbacks_response_200 import ListPartnerCommissionClawbacksResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    partner: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_partner: str | Unset = UNSET
    if not isinstance(partner, Unset):
        json_partner = str(partner)
    params["partner"] = json_partner


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/partners/commission-clawbacks",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListPartnerCommissionClawbacksResponse200 | None:
    if response.status_code == 200:
        response_200 = ListPartnerCommissionClawbacksResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListPartnerCommissionClawbacksResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    partner: UUID | Unset = UNSET,

) -> Response[Error | ListPartnerCommissionClawbacksResponse200]:
    """ List Outstanding Clawbacks

     >**Required Scope(s):** billing:read

    Clawbacks still to come off your partners' commission.

    Args:
        partner (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPartnerCommissionClawbacksResponse200]
     """


    kwargs = _get_kwargs(
        partner=partner,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    partner: UUID | Unset = UNSET,

) -> Error | ListPartnerCommissionClawbacksResponse200 | None:
    """ List Outstanding Clawbacks

     >**Required Scope(s):** billing:read

    Clawbacks still to come off your partners' commission.

    Args:
        partner (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPartnerCommissionClawbacksResponse200
     """


    return sync_detailed(
        client=client,
partner=partner,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    partner: UUID | Unset = UNSET,

) -> Response[Error | ListPartnerCommissionClawbacksResponse200]:
    """ List Outstanding Clawbacks

     >**Required Scope(s):** billing:read

    Clawbacks still to come off your partners' commission.

    Args:
        partner (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPartnerCommissionClawbacksResponse200]
     """


    kwargs = _get_kwargs(
        partner=partner,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    partner: UUID | Unset = UNSET,

) -> Error | ListPartnerCommissionClawbacksResponse200 | None:
    """ List Outstanding Clawbacks

     >**Required Scope(s):** billing:read

    Clawbacks still to come off your partners' commission.

    Args:
        partner (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPartnerCommissionClawbacksResponse200
     """


    return (await asyncio_detailed(
        client=client,
partner=partner,

    )).parsed
