from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_number_sms_delivery_response_200 import GetNumberSmsDeliveryResponse200
from typing import cast



def _get_kwargs(
    number: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/numbers/{number}/sms-delivery".format(number=quote(str(number), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetNumberSmsDeliveryResponse200 | None:
    if response.status_code == 200:
        response_200 = GetNumberSmsDeliveryResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetNumberSmsDeliveryResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    number: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetNumberSmsDeliveryResponse200]:
    """ Get SMS Delivery

     >**Required Scope(s):** sms:read

    Returns where a mobile number's inbound SMS are delivered. It is the same
    as `smsDelivery` on `GET /numbers/{number}`. A number that is not a mobile
    number reads `null`. We never return the secret, only whether one is set.

    A key limited to one end user reads only a number that end user holds.
    Any other number answers `404`, as a missing one does.

    Args:
        number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetNumberSmsDeliveryResponse200]
     """


    kwargs = _get_kwargs(
        number=number,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    number: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetNumberSmsDeliveryResponse200 | None:
    """ Get SMS Delivery

     >**Required Scope(s):** sms:read

    Returns where a mobile number's inbound SMS are delivered. It is the same
    as `smsDelivery` on `GET /numbers/{number}`. A number that is not a mobile
    number reads `null`. We never return the secret, only whether one is set.

    A key limited to one end user reads only a number that end user holds.
    Any other number answers `404`, as a missing one does.

    Args:
        number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetNumberSmsDeliveryResponse200
     """


    return sync_detailed(
        number=number,
client=client,

    ).parsed

async def asyncio_detailed(
    number: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetNumberSmsDeliveryResponse200]:
    """ Get SMS Delivery

     >**Required Scope(s):** sms:read

    Returns where a mobile number's inbound SMS are delivered. It is the same
    as `smsDelivery` on `GET /numbers/{number}`. A number that is not a mobile
    number reads `null`. We never return the secret, only whether one is set.

    A key limited to one end user reads only a number that end user holds.
    Any other number answers `404`, as a missing one does.

    Args:
        number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetNumberSmsDeliveryResponse200]
     """


    kwargs = _get_kwargs(
        number=number,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    number: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetNumberSmsDeliveryResponse200 | None:
    """ Get SMS Delivery

     >**Required Scope(s):** sms:read

    Returns where a mobile number's inbound SMS are delivered. It is the same
    as `smsDelivery` on `GET /numbers/{number}`. A number that is not a mobile
    number reads `null`. We never return the secret, only whether one is set.

    A key limited to one end user reads only a number that end user holds.
    Any other number answers `404`, as a missing one does.

    Args:
        number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetNumberSmsDeliveryResponse200
     """


    return (await asyncio_detailed(
        number=number,
client=client,

    )).parsed
