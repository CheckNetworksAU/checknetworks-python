from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_opticomm_provisioning_layer_2_destinations_response_200 import GetOpticommProvisioningLayer2DestinationsResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/opticomm/provisioning/layer2/destinations",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetOpticommProvisioningLayer2DestinationsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetOpticommProvisioningLayer2DestinationsResponse200.from_dict(response.json())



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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetOpticommProvisioningLayer2DestinationsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetOpticommProvisioningLayer2DestinationsResponse200]:
    """ List Layer 2 Link Destinations

     >**Required Scope(s):** data:read

    The active Layer 2 link destinations available to your account for Opticomm
    services — the outer VLANs (S-Tags) on your customer interconnects, where a
    Layer 2 service can be handed off to you. Use an `interconnectRef` from
    here as the `destination` when provisioning a Layer 2 order.

    **Not offered at the moment.** Layer 2 handoff is unavailable, and every
    request answers 422 with the reason.

    A single-tag interconnect carries all your services on one outer VLAN
    across every POI and carrier; it is presented under the reserved POI code
    `0NAT` and appears here as well as under nbn™.

    This is the carrier-scoped view of `GET /data/layer2/destinations`, which
    returns the same destinations across every carrier at once. New
    integrations should prefer that one.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetOpticommProvisioningLayer2DestinationsResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,

) -> Error | GetOpticommProvisioningLayer2DestinationsResponse200 | None:
    """ List Layer 2 Link Destinations

     >**Required Scope(s):** data:read

    The active Layer 2 link destinations available to your account for Opticomm
    services — the outer VLANs (S-Tags) on your customer interconnects, where a
    Layer 2 service can be handed off to you. Use an `interconnectRef` from
    here as the `destination` when provisioning a Layer 2 order.

    **Not offered at the moment.** Layer 2 handoff is unavailable, and every
    request answers 422 with the reason.

    A single-tag interconnect carries all your services on one outer VLAN
    across every POI and carrier; it is presented under the reserved POI code
    `0NAT` and appears here as well as under nbn™.

    This is the carrier-scoped view of `GET /data/layer2/destinations`, which
    returns the same destinations across every carrier at once. New
    integrations should prefer that one.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetOpticommProvisioningLayer2DestinationsResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetOpticommProvisioningLayer2DestinationsResponse200]:
    """ List Layer 2 Link Destinations

     >**Required Scope(s):** data:read

    The active Layer 2 link destinations available to your account for Opticomm
    services — the outer VLANs (S-Tags) on your customer interconnects, where a
    Layer 2 service can be handed off to you. Use an `interconnectRef` from
    here as the `destination` when provisioning a Layer 2 order.

    **Not offered at the moment.** Layer 2 handoff is unavailable, and every
    request answers 422 with the reason.

    A single-tag interconnect carries all your services on one outer VLAN
    across every POI and carrier; it is presented under the reserved POI code
    `0NAT` and appears here as well as under nbn™.

    This is the carrier-scoped view of `GET /data/layer2/destinations`, which
    returns the same destinations across every carrier at once. New
    integrations should prefer that one.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetOpticommProvisioningLayer2DestinationsResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,

) -> Error | GetOpticommProvisioningLayer2DestinationsResponse200 | None:
    """ List Layer 2 Link Destinations

     >**Required Scope(s):** data:read

    The active Layer 2 link destinations available to your account for Opticomm
    services — the outer VLANs (S-Tags) on your customer interconnects, where a
    Layer 2 service can be handed off to you. Use an `interconnectRef` from
    here as the `destination` when provisioning a Layer 2 order.

    **Not offered at the moment.** Layer 2 handoff is unavailable, and every
    request answers 422 with the reason.

    A single-tag interconnect carries all your services on one outer VLAN
    across every POI and carrier; it is presented under the reserved POI code
    `0NAT` and appears here as well as under nbn™.

    This is the carrier-scoped view of `GET /data/layer2/destinations`, which
    returns the same destinations across every carrier at once. New
    integrations should prefer that one.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetOpticommProvisioningLayer2DestinationsResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
