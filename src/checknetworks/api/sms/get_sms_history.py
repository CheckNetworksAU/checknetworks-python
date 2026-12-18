from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_sms_history_direction_item import check_get_sms_history_direction_item
from ...models.get_sms_history_direction_item import GetSmsHistoryDirectionItem
from ...models.get_sms_history_format import check_get_sms_history_format
from ...models.get_sms_history_format import GetSmsHistoryFormat
from ...models.get_sms_history_response_200 import GetSmsHistoryResponse200
from ...models.get_sms_history_sort import check_get_sms_history_sort
from ...models.get_sms_history_sort import GetSmsHistorySort
from ...models.get_sms_history_status import check_get_sms_history_status
from ...models.get_sms_history_status import GetSmsHistoryStatus
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    number: str,
    *,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    q: str | Unset = UNSET,
    status: GetSmsHistoryStatus | Unset = UNSET,
    format_: GetSmsHistoryFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    direction: list[GetSmsHistoryDirectionItem] | Unset = UNSET,
    sort: GetSmsHistorySort | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["from"] = from_

    params["to"] = to

    params["q"] = q

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_

    params["format"] = json_format_

    params["page"] = page

    params["perPage"] = per_page

    params["cursor"] = cursor

    json_direction: list[str] | Unset = UNSET
    if not isinstance(direction, Unset):
        json_direction = []
        for direction_item_data in direction:
            direction_item: str = direction_item_data
            json_direction.append(direction_item)


    params["direction"] = json_direction

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["updatedSince"] = updated_since

    params["createdFrom"] = created_from

    params["createdTo"] = created_to


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/sms/{number}".format(number=quote(str(number), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetSmsHistoryResponse200 | None:
    if response.status_code == 200:
        response_200 = GetSmsHistoryResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetSmsHistoryResponse200]:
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
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    q: str | Unset = UNSET,
    status: GetSmsHistoryStatus | Unset = UNSET,
    format_: GetSmsHistoryFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    direction: list[GetSmsHistoryDirectionItem] | Unset = UNSET,
    sort: GetSmsHistorySort | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Response[Error | GetSmsHistoryResponse200]:
    """ Get SMS History for Number

     >**Required Scope(s):** sms:read

    Returns the SMS message history (inbound and outbound) for a DID phone number on your account.

    Results come newest first. When you leave out `from`, the window is the
    **31 days** before `to`, and `to` is now when you leave it out; every page
    gives the window it used in `window`. Page numbers reach at most 10,000
    messages into the list (`page × perPage`); a deeper page returns `422` on
    `page`, and `total` is counted no further, with `totalIsBounded`. To walk
    every message while new ones arrive, follow `nextCursor`. Pass it back as
    `cursor` until it is `null`. A cursor page carries `perPage`, `window`,
    `nextCursor` and `results` only.

    The filters and the `format` export are those of `GET /sms`, within this
    number's messages.

    A key limited to one end user reads only a number that end user holds,
    or a sender of theirs, and only their messages on it. Any other number
    answers `404`, as a missing one does.

    Args:
        number (str):
        from_ (str | Unset):
        to (str | Unset):
        q (str | Unset):
        status (GetSmsHistoryStatus | Unset):
        format_ (GetSmsHistoryFormat | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        direction (list[GetSmsHistoryDirectionItem] | Unset):
        sort (GetSmsHistorySort | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetSmsHistoryResponse200]
     """


    kwargs = _get_kwargs(
        number=number,
from_=from_,
to=to,
q=q,
status=status,
format_=format_,
page=page,
per_page=per_page,
cursor=cursor,
direction=direction,
sort=sort,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    number: str,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    q: str | Unset = UNSET,
    status: GetSmsHistoryStatus | Unset = UNSET,
    format_: GetSmsHistoryFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    direction: list[GetSmsHistoryDirectionItem] | Unset = UNSET,
    sort: GetSmsHistorySort | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Error | GetSmsHistoryResponse200 | None:
    """ Get SMS History for Number

     >**Required Scope(s):** sms:read

    Returns the SMS message history (inbound and outbound) for a DID phone number on your account.

    Results come newest first. When you leave out `from`, the window is the
    **31 days** before `to`, and `to` is now when you leave it out; every page
    gives the window it used in `window`. Page numbers reach at most 10,000
    messages into the list (`page × perPage`); a deeper page returns `422` on
    `page`, and `total` is counted no further, with `totalIsBounded`. To walk
    every message while new ones arrive, follow `nextCursor`. Pass it back as
    `cursor` until it is `null`. A cursor page carries `perPage`, `window`,
    `nextCursor` and `results` only.

    The filters and the `format` export are those of `GET /sms`, within this
    number's messages.

    A key limited to one end user reads only a number that end user holds,
    or a sender of theirs, and only their messages on it. Any other number
    answers `404`, as a missing one does.

    Args:
        number (str):
        from_ (str | Unset):
        to (str | Unset):
        q (str | Unset):
        status (GetSmsHistoryStatus | Unset):
        format_ (GetSmsHistoryFormat | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        direction (list[GetSmsHistoryDirectionItem] | Unset):
        sort (GetSmsHistorySort | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetSmsHistoryResponse200
     """


    return sync_detailed(
        number=number,
client=client,
from_=from_,
to=to,
q=q,
status=status,
format_=format_,
page=page,
per_page=per_page,
cursor=cursor,
direction=direction,
sort=sort,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,

    ).parsed

async def asyncio_detailed(
    number: str,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    q: str | Unset = UNSET,
    status: GetSmsHistoryStatus | Unset = UNSET,
    format_: GetSmsHistoryFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    direction: list[GetSmsHistoryDirectionItem] | Unset = UNSET,
    sort: GetSmsHistorySort | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Response[Error | GetSmsHistoryResponse200]:
    """ Get SMS History for Number

     >**Required Scope(s):** sms:read

    Returns the SMS message history (inbound and outbound) for a DID phone number on your account.

    Results come newest first. When you leave out `from`, the window is the
    **31 days** before `to`, and `to` is now when you leave it out; every page
    gives the window it used in `window`. Page numbers reach at most 10,000
    messages into the list (`page × perPage`); a deeper page returns `422` on
    `page`, and `total` is counted no further, with `totalIsBounded`. To walk
    every message while new ones arrive, follow `nextCursor`. Pass it back as
    `cursor` until it is `null`. A cursor page carries `perPage`, `window`,
    `nextCursor` and `results` only.

    The filters and the `format` export are those of `GET /sms`, within this
    number's messages.

    A key limited to one end user reads only a number that end user holds,
    or a sender of theirs, and only their messages on it. Any other number
    answers `404`, as a missing one does.

    Args:
        number (str):
        from_ (str | Unset):
        to (str | Unset):
        q (str | Unset):
        status (GetSmsHistoryStatus | Unset):
        format_ (GetSmsHistoryFormat | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        direction (list[GetSmsHistoryDirectionItem] | Unset):
        sort (GetSmsHistorySort | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetSmsHistoryResponse200]
     """


    kwargs = _get_kwargs(
        number=number,
from_=from_,
to=to,
q=q,
status=status,
format_=format_,
page=page,
per_page=per_page,
cursor=cursor,
direction=direction,
sort=sort,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    number: str,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    q: str | Unset = UNSET,
    status: GetSmsHistoryStatus | Unset = UNSET,
    format_: GetSmsHistoryFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    direction: list[GetSmsHistoryDirectionItem] | Unset = UNSET,
    sort: GetSmsHistorySort | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Error | GetSmsHistoryResponse200 | None:
    """ Get SMS History for Number

     >**Required Scope(s):** sms:read

    Returns the SMS message history (inbound and outbound) for a DID phone number on your account.

    Results come newest first. When you leave out `from`, the window is the
    **31 days** before `to`, and `to` is now when you leave it out; every page
    gives the window it used in `window`. Page numbers reach at most 10,000
    messages into the list (`page × perPage`); a deeper page returns `422` on
    `page`, and `total` is counted no further, with `totalIsBounded`. To walk
    every message while new ones arrive, follow `nextCursor`. Pass it back as
    `cursor` until it is `null`. A cursor page carries `perPage`, `window`,
    `nextCursor` and `results` only.

    The filters and the `format` export are those of `GET /sms`, within this
    number's messages.

    A key limited to one end user reads only a number that end user holds,
    or a sender of theirs, and only their messages on it. Any other number
    answers `404`, as a missing one does.

    Args:
        number (str):
        from_ (str | Unset):
        to (str | Unset):
        q (str | Unset):
        status (GetSmsHistoryStatus | Unset):
        format_ (GetSmsHistoryFormat | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        direction (list[GetSmsHistoryDirectionItem] | Unset):
        sort (GetSmsHistorySort | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetSmsHistoryResponse200
     """


    return (await asyncio_detailed(
        number=number,
client=client,
from_=from_,
to=to,
q=q,
status=status,
format_=format_,
page=page,
per_page=per_page,
cursor=cursor,
direction=direction,
sort=sort,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,

    )).parsed
