from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_provisioning_response_200 import GetProvisioningResponse200
from typing import cast



def _get_kwargs(
    reference: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/provisioning/{reference}".format(reference=quote(str(reference), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetProvisioningResponse200 | None:
    if response.status_code == 200:
        response_200 = GetProvisioningResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetProvisioningResponse200]:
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

) -> Response[Error | GetProvisioningResponse200]:
    """ Get Provisioning Status (Order or Provisioning Request)

     >**Required Scope(s):** data:read

    Returns the provisioning status for one of your orders or provisioning
    requests. Accepts either an order reference (`PND…`/`ORD…`/`OPO…`) or a
    carrier provisioning-request id (`PRV…`) — both resolve to the same status.

    The `provisioning` block carries the carrier's connection detail (protocol,
    IP, speed plan, Layer 2 handoff tags) once the service has been provisioned;
    it is empty for an order still in flight.

    Args:
        reference (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetProvisioningResponse200]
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

) -> Error | GetProvisioningResponse200 | None:
    """ Get Provisioning Status (Order or Provisioning Request)

     >**Required Scope(s):** data:read

    Returns the provisioning status for one of your orders or provisioning
    requests. Accepts either an order reference (`PND…`/`ORD…`/`OPO…`) or a
    carrier provisioning-request id (`PRV…`) — both resolve to the same status.

    The `provisioning` block carries the carrier's connection detail (protocol,
    IP, speed plan, Layer 2 handoff tags) once the service has been provisioned;
    it is empty for an order still in flight.

    Args:
        reference (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetProvisioningResponse200
     """


    return sync_detailed(
        reference=reference,
client=client,

    ).parsed

async def asyncio_detailed(
    reference: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetProvisioningResponse200]:
    """ Get Provisioning Status (Order or Provisioning Request)

     >**Required Scope(s):** data:read

    Returns the provisioning status for one of your orders or provisioning
    requests. Accepts either an order reference (`PND…`/`ORD…`/`OPO…`) or a
    carrier provisioning-request id (`PRV…`) — both resolve to the same status.

    The `provisioning` block carries the carrier's connection detail (protocol,
    IP, speed plan, Layer 2 handoff tags) once the service has been provisioned;
    it is empty for an order still in flight.

    Args:
        reference (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetProvisioningResponse200]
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

) -> Error | GetProvisioningResponse200 | None:
    """ Get Provisioning Status (Order or Provisioning Request)

     >**Required Scope(s):** data:read

    Returns the provisioning status for one of your orders or provisioning
    requests. Accepts either an order reference (`PND…`/`ORD…`/`OPO…`) or a
    carrier provisioning-request id (`PRV…`) — both resolve to the same status.

    The `provisioning` block carries the carrier's connection detail (protocol,
    IP, speed plan, Layer 2 handoff tags) once the service has been provisioned;
    it is empty for an order still in flight.

    Args:
        reference (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetProvisioningResponse200
     """


    return (await asyncio_detailed(
        reference=reference,
client=client,

    )).parsed
