from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_radius_user_online_response_200 import GetDataRadiusUserOnlineResponse200
from ...models.get_data_radius_user_online_response_202 import GetDataRadiusUserOnlineResponse202
from typing import cast



def _get_kwargs(
    ref: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/radius/{ref}/online".format(ref=quote(str(ref), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataRadiusUserOnlineResponse200 | GetDataRadiusUserOnlineResponse202 | None:
    if response.status_code == 200:
        response_200 = GetDataRadiusUserOnlineResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = GetDataRadiusUserOnlineResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataRadiusUserOnlineResponse200 | GetDataRadiusUserOnlineResponse202]:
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

) -> Response[Error | GetDataRadiusUserOnlineResponse200 | GetDataRadiusUserOnlineResponse202]:
    """ Check Whether a User Is Online

     Says whether the user has a session up right now. A session that has
    stopped reporting accounting counts as gone.

    For some services we read the answer live on each request. If it cannot
    be read, the request fails with a 502 rather than guess.

    For a service on Opticomm's RADIUS, the answer comes from the latest
    session check at Opticomm. `retrievedAt` says when Opticomm reported it.
    Reading never asks Opticomm. To ask for a check, call
    `POST /data/radius/{ref}/session-check`. While a check is on its way,
    this answers `202`. Call again after `Retry-After`, or subscribe to
    `data.radius.sessionRetrieved`. With no check held, it answers
    `status: NotChecked`, which is neither online nor offline.

    A service handed to you at layer 2 on your interconnect never logs on to
    our RADIUS. It answers `status: NotOnOurRadius`, which is neither online
    nor offline.

    Limit: 2 a second and 30 a minute for the account, shared with
    `DELETE /data/radius/{ref}/session`.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataRadiusUserOnlineResponse200 | GetDataRadiusUserOnlineResponse202]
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

) -> Error | GetDataRadiusUserOnlineResponse200 | GetDataRadiusUserOnlineResponse202 | None:
    """ Check Whether a User Is Online

     Says whether the user has a session up right now. A session that has
    stopped reporting accounting counts as gone.

    For some services we read the answer live on each request. If it cannot
    be read, the request fails with a 502 rather than guess.

    For a service on Opticomm's RADIUS, the answer comes from the latest
    session check at Opticomm. `retrievedAt` says when Opticomm reported it.
    Reading never asks Opticomm. To ask for a check, call
    `POST /data/radius/{ref}/session-check`. While a check is on its way,
    this answers `202`. Call again after `Retry-After`, or subscribe to
    `data.radius.sessionRetrieved`. With no check held, it answers
    `status: NotChecked`, which is neither online nor offline.

    A service handed to you at layer 2 on your interconnect never logs on to
    our RADIUS. It answers `status: NotOnOurRadius`, which is neither online
    nor offline.

    Limit: 2 a second and 30 a minute for the account, shared with
    `DELETE /data/radius/{ref}/session`.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataRadiusUserOnlineResponse200 | GetDataRadiusUserOnlineResponse202
     """


    return sync_detailed(
        ref=ref,
client=client,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDataRadiusUserOnlineResponse200 | GetDataRadiusUserOnlineResponse202]:
    """ Check Whether a User Is Online

     Says whether the user has a session up right now. A session that has
    stopped reporting accounting counts as gone.

    For some services we read the answer live on each request. If it cannot
    be read, the request fails with a 502 rather than guess.

    For a service on Opticomm's RADIUS, the answer comes from the latest
    session check at Opticomm. `retrievedAt` says when Opticomm reported it.
    Reading never asks Opticomm. To ask for a check, call
    `POST /data/radius/{ref}/session-check`. While a check is on its way,
    this answers `202`. Call again after `Retry-After`, or subscribe to
    `data.radius.sessionRetrieved`. With no check held, it answers
    `status: NotChecked`, which is neither online nor offline.

    A service handed to you at layer 2 on your interconnect never logs on to
    our RADIUS. It answers `status: NotOnOurRadius`, which is neither online
    nor offline.

    Limit: 2 a second and 30 a minute for the account, shared with
    `DELETE /data/radius/{ref}/session`.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataRadiusUserOnlineResponse200 | GetDataRadiusUserOnlineResponse202]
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

) -> Error | GetDataRadiusUserOnlineResponse200 | GetDataRadiusUserOnlineResponse202 | None:
    """ Check Whether a User Is Online

     Says whether the user has a session up right now. A session that has
    stopped reporting accounting counts as gone.

    For some services we read the answer live on each request. If it cannot
    be read, the request fails with a 502 rather than guess.

    For a service on Opticomm's RADIUS, the answer comes from the latest
    session check at Opticomm. `retrievedAt` says when Opticomm reported it.
    Reading never asks Opticomm. To ask for a check, call
    `POST /data/radius/{ref}/session-check`. While a check is on its way,
    this answers `202`. Call again after `Retry-After`, or subscribe to
    `data.radius.sessionRetrieved`. With no check held, it answers
    `status: NotChecked`, which is neither online nor offline.

    A service handed to you at layer 2 on your interconnect never logs on to
    our RADIUS. It answers `status: NotOnOurRadius`, which is neither online
    nor offline.

    Limit: 2 a second and 30 a minute for the account, shared with
    `DELETE /data/radius/{ref}/session`.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataRadiusUserOnlineResponse200 | GetDataRadiusUserOnlineResponse202
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,

    )).parsed
