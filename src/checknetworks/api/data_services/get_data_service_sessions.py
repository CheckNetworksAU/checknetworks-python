from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_service_sessions_response_200 import GetDataServiceSessionsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["from"] = from_

    params["to"] = to

    params["page"] = page

    params["perPage"] = per_page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/services/{ref}/sessions".format(ref=quote(str(ref), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataServiceSessionsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataServiceSessionsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataServiceSessionsResponse200]:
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
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | GetDataServiceSessionsResponse200]:
    """ List a Service's Sessions

     Lists the service's connection sessions, newest first, as the portal's
    service page shows them. Each shows when it started and ended, how long
    it ran, its address, the bytes each way, the router's MAC and why it
    ended. Use it when your customer says the internet keeps dropping.

    - A service on our own network: our RADIUS accounting (`source`
      `checknetworks`).
    - An Opticomm Layer 3 service: the sessions in the last Session History
      test Opticomm answered (`source` `opticomm`). `retrievedAt` says when.
      Reading never starts a test at Opticomm. POST
      /data/services/{ref}/sessions/refresh asks for a new one.
    - A service whose sessions another carrier holds has no history here.
      That is `422`. Its current
      session is on GET /data/radius/{ref}/session.

    `from` and `to` keep the sessions that ran in that window. That is
    sessions started by `to` that are still open or ended at or after
    `from`. One request covers at most 90 days. `to` defaults to now, and
    `from` defaults to 90 days before `to`. A longer window is `422` naming
    `from`. To read an older or longer period, go 90 days at a time.

    Args:
        ref (str):
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceSessionsResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
from_=from_,
to=to,
page=page,
per_page=per_page,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ref: str,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | GetDataServiceSessionsResponse200 | None:
    """ List a Service's Sessions

     Lists the service's connection sessions, newest first, as the portal's
    service page shows them. Each shows when it started and ended, how long
    it ran, its address, the bytes each way, the router's MAC and why it
    ended. Use it when your customer says the internet keeps dropping.

    - A service on our own network: our RADIUS accounting (`source`
      `checknetworks`).
    - An Opticomm Layer 3 service: the sessions in the last Session History
      test Opticomm answered (`source` `opticomm`). `retrievedAt` says when.
      Reading never starts a test at Opticomm. POST
      /data/services/{ref}/sessions/refresh asks for a new one.
    - A service whose sessions another carrier holds has no history here.
      That is `422`. Its current
      session is on GET /data/radius/{ref}/session.

    `from` and `to` keep the sessions that ran in that window. That is
    sessions started by `to` that are still open or ended at or after
    `from`. One request covers at most 90 days. `to` defaults to now, and
    `from` defaults to 90 days before `to`. A longer window is `422` naming
    `from`. To read an older or longer period, go 90 days at a time.

    Args:
        ref (str):
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceSessionsResponse200
     """


    return sync_detailed(
        ref=ref,
client=client,
from_=from_,
to=to,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | GetDataServiceSessionsResponse200]:
    """ List a Service's Sessions

     Lists the service's connection sessions, newest first, as the portal's
    service page shows them. Each shows when it started and ended, how long
    it ran, its address, the bytes each way, the router's MAC and why it
    ended. Use it when your customer says the internet keeps dropping.

    - A service on our own network: our RADIUS accounting (`source`
      `checknetworks`).
    - An Opticomm Layer 3 service: the sessions in the last Session History
      test Opticomm answered (`source` `opticomm`). `retrievedAt` says when.
      Reading never starts a test at Opticomm. POST
      /data/services/{ref}/sessions/refresh asks for a new one.
    - A service whose sessions another carrier holds has no history here.
      That is `422`. Its current
      session is on GET /data/radius/{ref}/session.

    `from` and `to` keep the sessions that ran in that window. That is
    sessions started by `to` that are still open or ended at or after
    `from`. One request covers at most 90 days. `to` defaults to now, and
    `from` defaults to 90 days before `to`. A longer window is `422` naming
    `from`. To read an older or longer period, go 90 days at a time.

    Args:
        ref (str):
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceSessionsResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
from_=from_,
to=to,
page=page,
per_page=per_page,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ref: str,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | GetDataServiceSessionsResponse200 | None:
    """ List a Service's Sessions

     Lists the service's connection sessions, newest first, as the portal's
    service page shows them. Each shows when it started and ended, how long
    it ran, its address, the bytes each way, the router's MAC and why it
    ended. Use it when your customer says the internet keeps dropping.

    - A service on our own network: our RADIUS accounting (`source`
      `checknetworks`).
    - An Opticomm Layer 3 service: the sessions in the last Session History
      test Opticomm answered (`source` `opticomm`). `retrievedAt` says when.
      Reading never starts a test at Opticomm. POST
      /data/services/{ref}/sessions/refresh asks for a new one.
    - A service whose sessions another carrier holds has no history here.
      That is `422`. Its current
      session is on GET /data/radius/{ref}/session.

    `from` and `to` keep the sessions that ran in that window. That is
    sessions started by `to` that are still open or ended at or after
    `from`. One request covers at most 90 days. `to` defaults to now, and
    `from` defaults to 90 days before `to`. A longer window is `422` naming
    `from`. To read an older or longer period, go 90 days at a time.

    Args:
        ref (str):
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceSessionsResponse200
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
from_=from_,
to=to,
page=page,
per_page=per_page,

    )).parsed
