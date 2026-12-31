from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_call_recordings_direction import check_list_call_recordings_direction
from ...models.list_call_recordings_direction import ListCallRecordingsDirection
from ...models.list_call_recordings_response_200 import ListCallRecordingsResponse200
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    from_: datetime.date | datetime.datetime | Unset = UNSET,
    to: datetime.date | datetime.datetime | Unset = UNSET,
    trunk: str | Unset = UNSET,
    direction: ListCallRecordingsDirection | Unset = UNSET,
    trigger: str | Unset = UNSET,
    q: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_from_: str | Unset
    if isinstance(from_, Unset):
        json_from_ = UNSET
    elif isinstance(from_, datetime.datetime):
        json_from_ = from_.isoformat()
    else:
        json_from_ = from_.isoformat()

    params["from"] = json_from_

    json_to: str | Unset
    if isinstance(to, Unset):
        json_to = UNSET
    elif isinstance(to, datetime.datetime):
        json_to = to.isoformat()
    else:
        json_to = to.isoformat()

    params["to"] = json_to

    params["trunk"] = trunk

    json_direction: str | Unset = UNSET
    if not isinstance(direction, Unset):
        json_direction = direction

    params["direction"] = json_direction

    params["trigger"] = trigger

    params["q"] = q

    params["cursor"] = cursor

    params["perPage"] = per_page

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/voice/recordings",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListCallRecordingsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListCallRecordingsResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListCallRecordingsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    from_: datetime.date | datetime.datetime | Unset = UNSET,
    to: datetime.date | datetime.datetime | Unset = UNSET,
    trunk: str | Unset = UNSET,
    direction: ListCallRecordingsDirection | Unset = UNSET,
    trigger: str | Unset = UNSET,
    q: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | ListCallRecordingsResponse200]:
    """ List Call Recordings

     >**Required Scope(s):** recordings:read

    Returns the recordings of calls on your trunks, newest first, as the Call
    Recordings page of the portal lists them. Follow `nextCursor` for the next
    page until it is `null`. The call answers `403` while call recording is
    not available on your account.

    Args:
        from_ (datetime.date | datetime.datetime | Unset):
        to (datetime.date | datetime.datetime | Unset):
        trunk (str | Unset):
        direction (ListCallRecordingsDirection | Unset):
        trigger (str | Unset):
        q (str | Unset):
        cursor (str | Unset):
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListCallRecordingsResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
trunk=trunk,
direction=direction,
trigger=trigger,
q=q,
cursor=cursor,
per_page=per_page,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    from_: datetime.date | datetime.datetime | Unset = UNSET,
    to: datetime.date | datetime.datetime | Unset = UNSET,
    trunk: str | Unset = UNSET,
    direction: ListCallRecordingsDirection | Unset = UNSET,
    trigger: str | Unset = UNSET,
    q: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | ListCallRecordingsResponse200 | None:
    """ List Call Recordings

     >**Required Scope(s):** recordings:read

    Returns the recordings of calls on your trunks, newest first, as the Call
    Recordings page of the portal lists them. Follow `nextCursor` for the next
    page until it is `null`. The call answers `403` while call recording is
    not available on your account.

    Args:
        from_ (datetime.date | datetime.datetime | Unset):
        to (datetime.date | datetime.datetime | Unset):
        trunk (str | Unset):
        direction (ListCallRecordingsDirection | Unset):
        trigger (str | Unset):
        q (str | Unset):
        cursor (str | Unset):
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListCallRecordingsResponse200
     """


    return sync_detailed(
        client=client,
from_=from_,
to=to,
trunk=trunk,
direction=direction,
trigger=trigger,
q=q,
cursor=cursor,
per_page=per_page,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    from_: datetime.date | datetime.datetime | Unset = UNSET,
    to: datetime.date | datetime.datetime | Unset = UNSET,
    trunk: str | Unset = UNSET,
    direction: ListCallRecordingsDirection | Unset = UNSET,
    trigger: str | Unset = UNSET,
    q: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | ListCallRecordingsResponse200]:
    """ List Call Recordings

     >**Required Scope(s):** recordings:read

    Returns the recordings of calls on your trunks, newest first, as the Call
    Recordings page of the portal lists them. Follow `nextCursor` for the next
    page until it is `null`. The call answers `403` while call recording is
    not available on your account.

    Args:
        from_ (datetime.date | datetime.datetime | Unset):
        to (datetime.date | datetime.datetime | Unset):
        trunk (str | Unset):
        direction (ListCallRecordingsDirection | Unset):
        trigger (str | Unset):
        q (str | Unset):
        cursor (str | Unset):
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListCallRecordingsResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
trunk=trunk,
direction=direction,
trigger=trigger,
q=q,
cursor=cursor,
per_page=per_page,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    from_: datetime.date | datetime.datetime | Unset = UNSET,
    to: datetime.date | datetime.datetime | Unset = UNSET,
    trunk: str | Unset = UNSET,
    direction: ListCallRecordingsDirection | Unset = UNSET,
    trigger: str | Unset = UNSET,
    q: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | ListCallRecordingsResponse200 | None:
    """ List Call Recordings

     >**Required Scope(s):** recordings:read

    Returns the recordings of calls on your trunks, newest first, as the Call
    Recordings page of the portal lists them. Follow `nextCursor` for the next
    page until it is `null`. The call answers `403` while call recording is
    not available on your account.

    Args:
        from_ (datetime.date | datetime.datetime | Unset):
        to (datetime.date | datetime.datetime | Unset):
        trunk (str | Unset):
        direction (ListCallRecordingsDirection | Unset):
        trigger (str | Unset):
        q (str | Unset):
        cursor (str | Unset):
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListCallRecordingsResponse200
     """


    return (await asyncio_detailed(
        client=client,
from_=from_,
to=to,
trunk=trunk,
direction=direction,
trigger=trigger,
q=q,
cursor=cursor,
per_page=per_page,
brand=brand,

    )).parsed
