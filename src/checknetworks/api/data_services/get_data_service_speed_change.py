from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_service_speed_change_response_200 import GetDataServiceSpeedChangeResponse200
from typing import cast



def _get_kwargs(
    ref: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/services/{ref}/speed-change".format(ref=quote(str(ref), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataServiceSpeedChangeResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataServiceSpeedChangeResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataServiceSpeedChangeResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDataServiceSpeedChangeResponse200]:
    """ List a Service's Speed Options

     Lists the speeds the service can change to, each priced for your account
    as the portal's Change Speed window prices it. The list is the same for an
    NBN and an Opticomm service: plans we sell, that the premises can take, in
    the same family as the plan the service is on now.

    `monthlyPrice` is the new plan's monthly price and `monthlyChange` the
    difference from `currentMonthlyPrice`, negative for a lower plan. Billing
    moves to the new price from the day the carrier completes the change,
    pro-rated. A lower plan inside the contract term has an early termination
    charge when the change completes, and the term ends with it.

    When no speed is offered, `options` is empty and `notOfferedReason` says
    why: the service is not live, the premises' speeds could not be checked
    just now (ask again shortly), or no other speed is available there.
    Reading the options changes nothing.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceSpeedChangeResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ref: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetDataServiceSpeedChangeResponse200 | None:
    """ List a Service's Speed Options

     Lists the speeds the service can change to, each priced for your account
    as the portal's Change Speed window prices it. The list is the same for an
    NBN and an Opticomm service: plans we sell, that the premises can take, in
    the same family as the plan the service is on now.

    `monthlyPrice` is the new plan's monthly price and `monthlyChange` the
    difference from `currentMonthlyPrice`, negative for a lower plan. Billing
    moves to the new price from the day the carrier completes the change,
    pro-rated. A lower plan inside the contract term has an early termination
    charge when the change completes, and the term ends with it.

    When no speed is offered, `options` is empty and `notOfferedReason` says
    why: the service is not live, the premises' speeds could not be checked
    just now (ask again shortly), or no other speed is available there.
    Reading the options changes nothing.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceSpeedChangeResponse200
     """


    return sync_detailed(
        ref=ref,
client=client,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDataServiceSpeedChangeResponse200]:
    """ List a Service's Speed Options

     Lists the speeds the service can change to, each priced for your account
    as the portal's Change Speed window prices it. The list is the same for an
    NBN and an Opticomm service: plans we sell, that the premises can take, in
    the same family as the plan the service is on now.

    `monthlyPrice` is the new plan's monthly price and `monthlyChange` the
    difference from `currentMonthlyPrice`, negative for a lower plan. Billing
    moves to the new price from the day the carrier completes the change,
    pro-rated. A lower plan inside the contract term has an early termination
    charge when the change completes, and the term ends with it.

    When no speed is offered, `options` is empty and `notOfferedReason` says
    why: the service is not live, the premises' speeds could not be checked
    just now (ask again shortly), or no other speed is available there.
    Reading the options changes nothing.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceSpeedChangeResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ref: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetDataServiceSpeedChangeResponse200 | None:
    """ List a Service's Speed Options

     Lists the speeds the service can change to, each priced for your account
    as the portal's Change Speed window prices it. The list is the same for an
    NBN and an Opticomm service: plans we sell, that the premises can take, in
    the same family as the plan the service is on now.

    `monthlyPrice` is the new plan's monthly price and `monthlyChange` the
    difference from `currentMonthlyPrice`, negative for a lower plan. Billing
    moves to the new price from the day the carrier completes the change,
    pro-rated. A lower plan inside the contract term has an early termination
    charge when the change completes, and the term ends with it.

    When no speed is offered, `options` is empty and `notOfferedReason` says
    why: the service is not live, the premises' speeds could not be checked
    just now (ask again shortly), or no other speed is available there.
    Reading the options changes nothing.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceSpeedChangeResponse200
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,

    )).parsed
