from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_layer_2_destinations_carrier import check_get_data_layer_2_destinations_carrier
from ...models.get_data_layer_2_destinations_carrier import GetDataLayer2DestinationsCarrier
from ...models.get_data_layer_2_destinations_response_200 import GetDataLayer2DestinationsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    carrier: GetDataLayer2DestinationsCarrier | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_carrier: str | Unset = UNSET
    if not isinstance(carrier, Unset):
        json_carrier = carrier

    params["carrier"] = json_carrier


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/layer2/destinations",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetDataLayer2DestinationsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataLayer2DestinationsResponse200.from_dict(response.json())



        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetDataLayer2DestinationsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    carrier: GetDataLayer2DestinationsCarrier | Unset = UNSET,

) -> Response[Error | GetDataLayer2DestinationsResponse200]:
    """ List Layer 2 Link Destinations

     >**Required Scope(s):** data:read

    The active Layer 2 link destinations available to your account — the outer
    VLANs (S-Tags) on your customer interconnects, where a Layer 2 service can
    be handed off to you.

    **Not offered at the moment.** Layer 2 handoff is unavailable, so there is
    nothing to order on, and every request answers 422 with the reason, as
    `POST /data/provisioning/layer2` does.

    Each destination's carrier is derived from its Point of Interconnect. A
    single-tag interconnect carries all your services on one outer VLAN across
    every POI and carrier; it is presented under the reserved POI code `0NAT`
    and serves both NBN and Opticomm.

    Args:
        carrier (GetDataLayer2DestinationsCarrier | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataLayer2DestinationsResponse200]
     """


    kwargs = _get_kwargs(
        carrier=carrier,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    carrier: GetDataLayer2DestinationsCarrier | Unset = UNSET,

) -> Error | GetDataLayer2DestinationsResponse200 | None:
    """ List Layer 2 Link Destinations

     >**Required Scope(s):** data:read

    The active Layer 2 link destinations available to your account — the outer
    VLANs (S-Tags) on your customer interconnects, where a Layer 2 service can
    be handed off to you.

    **Not offered at the moment.** Layer 2 handoff is unavailable, so there is
    nothing to order on, and every request answers 422 with the reason, as
    `POST /data/provisioning/layer2` does.

    Each destination's carrier is derived from its Point of Interconnect. A
    single-tag interconnect carries all your services on one outer VLAN across
    every POI and carrier; it is presented under the reserved POI code `0NAT`
    and serves both NBN and Opticomm.

    Args:
        carrier (GetDataLayer2DestinationsCarrier | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataLayer2DestinationsResponse200
     """


    return sync_detailed(
        client=client,
carrier=carrier,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    carrier: GetDataLayer2DestinationsCarrier | Unset = UNSET,

) -> Response[Error | GetDataLayer2DestinationsResponse200]:
    """ List Layer 2 Link Destinations

     >**Required Scope(s):** data:read

    The active Layer 2 link destinations available to your account — the outer
    VLANs (S-Tags) on your customer interconnects, where a Layer 2 service can
    be handed off to you.

    **Not offered at the moment.** Layer 2 handoff is unavailable, so there is
    nothing to order on, and every request answers 422 with the reason, as
    `POST /data/provisioning/layer2` does.

    Each destination's carrier is derived from its Point of Interconnect. A
    single-tag interconnect carries all your services on one outer VLAN across
    every POI and carrier; it is presented under the reserved POI code `0NAT`
    and serves both NBN and Opticomm.

    Args:
        carrier (GetDataLayer2DestinationsCarrier | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataLayer2DestinationsResponse200]
     """


    kwargs = _get_kwargs(
        carrier=carrier,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    carrier: GetDataLayer2DestinationsCarrier | Unset = UNSET,

) -> Error | GetDataLayer2DestinationsResponse200 | None:
    """ List Layer 2 Link Destinations

     >**Required Scope(s):** data:read

    The active Layer 2 link destinations available to your account — the outer
    VLANs (S-Tags) on your customer interconnects, where a Layer 2 service can
    be handed off to you.

    **Not offered at the moment.** Layer 2 handoff is unavailable, so there is
    nothing to order on, and every request answers 422 with the reason, as
    `POST /data/provisioning/layer2` does.

    Each destination's carrier is derived from its Point of Interconnect. A
    single-tag interconnect carries all your services on one outer VLAN across
    every POI and carrier; it is presented under the reserved POI code `0NAT`
    and serves both NBN and Opticomm.

    Args:
        carrier (GetDataLayer2DestinationsCarrier | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataLayer2DestinationsResponse200
     """


    return (await asyncio_detailed(
        client=client,
carrier=carrier,

    )).parsed
