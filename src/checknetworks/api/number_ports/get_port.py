from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_port_response_200 import GetPortResponse200
from typing import cast



def _get_kwargs(
    reference: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/ports/{reference}".format(reference=quote(str(reference), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetPortResponse200 | None:
    if response.status_code == 200:
        response_200 = GetPortResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetPortResponse200]:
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

) -> Response[Error | GetPortResponse200]:
    """ Get Number Port

     >**Required Scope(s):** voice:read

    Returns one port, as the portal's port page shows it. You get these
    fields:

    - Its real `state`.
    - Who it is `waitingOn`, and the `nextStep`.
    - Whether it needs `attention`, and why.
    - Its `history`, step by step with dates.
    - The cutover you asked for (`preferredCutoverOn`) and the booked one
      (`scheduledFor`).
    - Why it stopped (`statusReason`).

    A mobile port also carries its `verificationCode` dates and the number of
    wrong codes it can still take.

    A scheduled fixed-line or inbound port carries `testFrom`, when its
    numbers start routing on our network to test your PBX.

    Args:
        reference (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetPortResponse200]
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

) -> Error | GetPortResponse200 | None:
    """ Get Number Port

     >**Required Scope(s):** voice:read

    Returns one port, as the portal's port page shows it. You get these
    fields:

    - Its real `state`.
    - Who it is `waitingOn`, and the `nextStep`.
    - Whether it needs `attention`, and why.
    - Its `history`, step by step with dates.
    - The cutover you asked for (`preferredCutoverOn`) and the booked one
      (`scheduledFor`).
    - Why it stopped (`statusReason`).

    A mobile port also carries its `verificationCode` dates and the number of
    wrong codes it can still take.

    A scheduled fixed-line or inbound port carries `testFrom`, when its
    numbers start routing on our network to test your PBX.

    Args:
        reference (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetPortResponse200
     """


    return sync_detailed(
        reference=reference,
client=client,

    ).parsed

async def asyncio_detailed(
    reference: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetPortResponse200]:
    """ Get Number Port

     >**Required Scope(s):** voice:read

    Returns one port, as the portal's port page shows it. You get these
    fields:

    - Its real `state`.
    - Who it is `waitingOn`, and the `nextStep`.
    - Whether it needs `attention`, and why.
    - Its `history`, step by step with dates.
    - The cutover you asked for (`preferredCutoverOn`) and the booked one
      (`scheduledFor`).
    - Why it stopped (`statusReason`).

    A mobile port also carries its `verificationCode` dates and the number of
    wrong codes it can still take.

    A scheduled fixed-line or inbound port carries `testFrom`, when its
    numbers start routing on our network to test your PBX.

    Args:
        reference (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetPortResponse200]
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

) -> Error | GetPortResponse200 | None:
    """ Get Number Port

     >**Required Scope(s):** voice:read

    Returns one port, as the portal's port page shows it. You get these
    fields:

    - Its real `state`.
    - Who it is `waitingOn`, and the `nextStep`.
    - Whether it needs `attention`, and why.
    - Its `history`, step by step with dates.
    - The cutover you asked for (`preferredCutoverOn`) and the booked one
      (`scheduledFor`).
    - Why it stopped (`statusReason`).

    A mobile port also carries its `verificationCode` dates and the number of
    wrong codes it can still take.

    A scheduled fixed-line or inbound port carries `testFrom`, when its
    numbers start routing on our network to test your PBX.

    Args:
        reference (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetPortResponse200
     """


    return (await asyncio_detailed(
        reference=reference,
client=client,

    )).parsed
