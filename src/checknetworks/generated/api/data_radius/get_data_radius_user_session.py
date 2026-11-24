from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_radius_user_session_response_200 import GetDataRadiusUserSessionResponse200
from ...models.get_data_radius_user_session_response_202 import GetDataRadiusUserSessionResponse202
from typing import cast



def _get_kwargs(
    ref: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/radius/{ref}/session".format(ref=quote(str(ref), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetDataRadiusUserSessionResponse200 | GetDataRadiusUserSessionResponse202 | None:
    if response.status_code == 200:
        response_200 = GetDataRadiusUserSessionResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = GetDataRadiusUserSessionResponse202.from_dict(response.json())



        return response_202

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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetDataRadiusUserSessionResponse200 | GetDataRadiusUserSessionResponse202]:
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

) -> Response[Error | GetDataRadiusUserSessionResponse200 | GetDataRadiusUserSessionResponse202]:
    """ Retrieve the Current Session

     The user's current session — when it came up, how long it has been up,
    the address it holds and the traffic it has passed.

    `result` is null where nothing is connected.

    For a service on Kinetix's RADIUS, the session is read live from Kinetix
    on each request. If Kinetix does not answer, the request fails with a 502,
    so a null `result` always means nothing is connected.

    For a service on Opticomm's RADIUS, the session comes from the latest
    session check at Opticomm; its `lastSeenAt` is when Opticomm reported
    it. Reading never asks Opticomm: a check is asked for with
    `POST /data/radius/{ref}/session-check`. While one is on its way this
    answers `202`: call again after `Retry-After`, or subscribe to
    `data.radius.sessionRetrieved`. With no check held it answers
    `status: NotChecked`, never a null that would read as not connected.

    A service handed to you at layer 2 on your interconnect never logs on to
    our RADIUS: it answers `status: NotOnOurRadius`, never a null.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataRadiusUserSessionResponse200 | GetDataRadiusUserSessionResponse202]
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

) -> Error | GetDataRadiusUserSessionResponse200 | GetDataRadiusUserSessionResponse202 | None:
    """ Retrieve the Current Session

     The user's current session — when it came up, how long it has been up,
    the address it holds and the traffic it has passed.

    `result` is null where nothing is connected.

    For a service on Kinetix's RADIUS, the session is read live from Kinetix
    on each request. If Kinetix does not answer, the request fails with a 502,
    so a null `result` always means nothing is connected.

    For a service on Opticomm's RADIUS, the session comes from the latest
    session check at Opticomm; its `lastSeenAt` is when Opticomm reported
    it. Reading never asks Opticomm: a check is asked for with
    `POST /data/radius/{ref}/session-check`. While one is on its way this
    answers `202`: call again after `Retry-After`, or subscribe to
    `data.radius.sessionRetrieved`. With no check held it answers
    `status: NotChecked`, never a null that would read as not connected.

    A service handed to you at layer 2 on your interconnect never logs on to
    our RADIUS: it answers `status: NotOnOurRadius`, never a null.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataRadiusUserSessionResponse200 | GetDataRadiusUserSessionResponse202
     """


    return sync_detailed(
        ref=ref,
client=client,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDataRadiusUserSessionResponse200 | GetDataRadiusUserSessionResponse202]:
    """ Retrieve the Current Session

     The user's current session — when it came up, how long it has been up,
    the address it holds and the traffic it has passed.

    `result` is null where nothing is connected.

    For a service on Kinetix's RADIUS, the session is read live from Kinetix
    on each request. If Kinetix does not answer, the request fails with a 502,
    so a null `result` always means nothing is connected.

    For a service on Opticomm's RADIUS, the session comes from the latest
    session check at Opticomm; its `lastSeenAt` is when Opticomm reported
    it. Reading never asks Opticomm: a check is asked for with
    `POST /data/radius/{ref}/session-check`. While one is on its way this
    answers `202`: call again after `Retry-After`, or subscribe to
    `data.radius.sessionRetrieved`. With no check held it answers
    `status: NotChecked`, never a null that would read as not connected.

    A service handed to you at layer 2 on your interconnect never logs on to
    our RADIUS: it answers `status: NotOnOurRadius`, never a null.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataRadiusUserSessionResponse200 | GetDataRadiusUserSessionResponse202]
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

) -> Error | GetDataRadiusUserSessionResponse200 | GetDataRadiusUserSessionResponse202 | None:
    """ Retrieve the Current Session

     The user's current session — when it came up, how long it has been up,
    the address it holds and the traffic it has passed.

    `result` is null where nothing is connected.

    For a service on Kinetix's RADIUS, the session is read live from Kinetix
    on each request. If Kinetix does not answer, the request fails with a 502,
    so a null `result` always means nothing is connected.

    For a service on Opticomm's RADIUS, the session comes from the latest
    session check at Opticomm; its `lastSeenAt` is when Opticomm reported
    it. Reading never asks Opticomm: a check is asked for with
    `POST /data/radius/{ref}/session-check`. While one is on its way this
    answers `202`: call again after `Retry-After`, or subscribe to
    `data.radius.sessionRetrieved`. With no check held it answers
    `status: NotChecked`, never a null that would read as not connected.

    A service handed to you at layer 2 on your interconnect never logs on to
    our RADIUS: it answers `status: NotOnOurRadius`, never a null.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataRadiusUserSessionResponse200 | GetDataRadiusUserSessionResponse202
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,

    )).parsed
