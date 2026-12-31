from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_sms_direction_item import check_list_sms_direction_item
from ...models.list_sms_direction_item import ListSmsDirectionItem
from ...models.list_sms_format import check_list_sms_format
from ...models.list_sms_format import ListSmsFormat
from ...models.list_sms_response_200 import ListSmsResponse200
from ...models.list_sms_sort import check_list_sms_sort
from ...models.list_sms_sort import ListSmsSort
from ...models.list_sms_status import check_list_sms_status
from ...models.list_sms_status import ListSmsStatus
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    direction: list[ListSmsDirectionItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: ListSmsSort | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    q: str | Unset = UNSET,
    status: ListSmsStatus | Unset = UNSET,
    format_: ListSmsFormat | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_direction: list[str] | Unset = UNSET
    if not isinstance(direction, Unset):
        json_direction = []
        for direction_item_data in direction:
            direction_item: str = direction_item_data
            json_direction.append(direction_item)


    params["direction"] = json_direction

    params["page"] = page

    params["perPage"] = per_page

    params["cursor"] = cursor

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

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

    params["updatedSince"] = updated_since

    params["createdFrom"] = created_from

    params["createdTo"] = created_to

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/sms",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListSmsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListSmsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListSmsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    direction: list[ListSmsDirectionItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: ListSmsSort | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    q: str | Unset = UNSET,
    status: ListSmsStatus | Unset = UNSET,
    format_: ListSmsFormat | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | ListSmsResponse200]:
    """ List SMS Messages

     >**Required Scope(s):** sms:read

    Returns every SMS on your account, newest first. It covers sent and
    received messages, whatever sender they went out from.

    Use this endpoint when you want your account's traffic rather than one
    number's. It also covers senders that `GET /sms/{number}` cannot reach on
    their own. To follow one message you sent, read
    `GET /sms/messages/{messageId}`. That is the `Location` of the send.

    Filter by `direction`, by a `from` and `to` range on when the message was
    sent, by a `q` search over the numbers and the text, and by `status`. For
    a large pull, `format=csv` or `format=ndjson` streams every match as one
    download.

    When you leave out `from`, the window is the **31 days** before `to`, and
    `to` is now when you leave it out. Every page gives the window it used in
    `window`. To walk further back, send `from`.

    Page numbers reach at most 10,000 messages into the list, which is
    `page × perPage`. A deeper page returns `422` on `page`. `total` is exact
    up to 10,000; beyond that it reads 10,000 with `totalIsBounded: true`.
    To walk every message while new ones arrive, follow `nextCursor`. Pass it
    back as `cursor` until it is `null`. A cursor page carries `perPage`,
    `window`, `nextCursor` and `results` only. Send `from` and `to` to pin a
    cursor walk to one window.

    We audit reads of message content. An export is audited once, with its
    filters and count. We never record the text.

    A key limited to one end user sees only that end user's messages. Messages
    of your own and of your other end users are left out.

    Args:
        direction (list[ListSmsDirectionItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        sort (ListSmsSort | Unset):
        from_ (str | Unset):
        to (str | Unset):
        q (str | Unset):
        status (ListSmsStatus | Unset):
        format_ (ListSmsFormat | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListSmsResponse200]
     """


    kwargs = _get_kwargs(
        direction=direction,
page=page,
per_page=per_page,
cursor=cursor,
sort=sort,
from_=from_,
to=to,
q=q,
status=status,
format_=format_,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    direction: list[ListSmsDirectionItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: ListSmsSort | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    q: str | Unset = UNSET,
    status: ListSmsStatus | Unset = UNSET,
    format_: ListSmsFormat | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | ListSmsResponse200 | None:
    """ List SMS Messages

     >**Required Scope(s):** sms:read

    Returns every SMS on your account, newest first. It covers sent and
    received messages, whatever sender they went out from.

    Use this endpoint when you want your account's traffic rather than one
    number's. It also covers senders that `GET /sms/{number}` cannot reach on
    their own. To follow one message you sent, read
    `GET /sms/messages/{messageId}`. That is the `Location` of the send.

    Filter by `direction`, by a `from` and `to` range on when the message was
    sent, by a `q` search over the numbers and the text, and by `status`. For
    a large pull, `format=csv` or `format=ndjson` streams every match as one
    download.

    When you leave out `from`, the window is the **31 days** before `to`, and
    `to` is now when you leave it out. Every page gives the window it used in
    `window`. To walk further back, send `from`.

    Page numbers reach at most 10,000 messages into the list, which is
    `page × perPage`. A deeper page returns `422` on `page`. `total` is exact
    up to 10,000; beyond that it reads 10,000 with `totalIsBounded: true`.
    To walk every message while new ones arrive, follow `nextCursor`. Pass it
    back as `cursor` until it is `null`. A cursor page carries `perPage`,
    `window`, `nextCursor` and `results` only. Send `from` and `to` to pin a
    cursor walk to one window.

    We audit reads of message content. An export is audited once, with its
    filters and count. We never record the text.

    A key limited to one end user sees only that end user's messages. Messages
    of your own and of your other end users are left out.

    Args:
        direction (list[ListSmsDirectionItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        sort (ListSmsSort | Unset):
        from_ (str | Unset):
        to (str | Unset):
        q (str | Unset):
        status (ListSmsStatus | Unset):
        format_ (ListSmsFormat | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListSmsResponse200
     """


    return sync_detailed(
        client=client,
direction=direction,
page=page,
per_page=per_page,
cursor=cursor,
sort=sort,
from_=from_,
to=to,
q=q,
status=status,
format_=format_,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    direction: list[ListSmsDirectionItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: ListSmsSort | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    q: str | Unset = UNSET,
    status: ListSmsStatus | Unset = UNSET,
    format_: ListSmsFormat | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | ListSmsResponse200]:
    """ List SMS Messages

     >**Required Scope(s):** sms:read

    Returns every SMS on your account, newest first. It covers sent and
    received messages, whatever sender they went out from.

    Use this endpoint when you want your account's traffic rather than one
    number's. It also covers senders that `GET /sms/{number}` cannot reach on
    their own. To follow one message you sent, read
    `GET /sms/messages/{messageId}`. That is the `Location` of the send.

    Filter by `direction`, by a `from` and `to` range on when the message was
    sent, by a `q` search over the numbers and the text, and by `status`. For
    a large pull, `format=csv` or `format=ndjson` streams every match as one
    download.

    When you leave out `from`, the window is the **31 days** before `to`, and
    `to` is now when you leave it out. Every page gives the window it used in
    `window`. To walk further back, send `from`.

    Page numbers reach at most 10,000 messages into the list, which is
    `page × perPage`. A deeper page returns `422` on `page`. `total` is exact
    up to 10,000; beyond that it reads 10,000 with `totalIsBounded: true`.
    To walk every message while new ones arrive, follow `nextCursor`. Pass it
    back as `cursor` until it is `null`. A cursor page carries `perPage`,
    `window`, `nextCursor` and `results` only. Send `from` and `to` to pin a
    cursor walk to one window.

    We audit reads of message content. An export is audited once, with its
    filters and count. We never record the text.

    A key limited to one end user sees only that end user's messages. Messages
    of your own and of your other end users are left out.

    Args:
        direction (list[ListSmsDirectionItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        sort (ListSmsSort | Unset):
        from_ (str | Unset):
        to (str | Unset):
        q (str | Unset):
        status (ListSmsStatus | Unset):
        format_ (ListSmsFormat | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListSmsResponse200]
     """


    kwargs = _get_kwargs(
        direction=direction,
page=page,
per_page=per_page,
cursor=cursor,
sort=sort,
from_=from_,
to=to,
q=q,
status=status,
format_=format_,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    direction: list[ListSmsDirectionItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: ListSmsSort | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    q: str | Unset = UNSET,
    status: ListSmsStatus | Unset = UNSET,
    format_: ListSmsFormat | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | ListSmsResponse200 | None:
    """ List SMS Messages

     >**Required Scope(s):** sms:read

    Returns every SMS on your account, newest first. It covers sent and
    received messages, whatever sender they went out from.

    Use this endpoint when you want your account's traffic rather than one
    number's. It also covers senders that `GET /sms/{number}` cannot reach on
    their own. To follow one message you sent, read
    `GET /sms/messages/{messageId}`. That is the `Location` of the send.

    Filter by `direction`, by a `from` and `to` range on when the message was
    sent, by a `q` search over the numbers and the text, and by `status`. For
    a large pull, `format=csv` or `format=ndjson` streams every match as one
    download.

    When you leave out `from`, the window is the **31 days** before `to`, and
    `to` is now when you leave it out. Every page gives the window it used in
    `window`. To walk further back, send `from`.

    Page numbers reach at most 10,000 messages into the list, which is
    `page × perPage`. A deeper page returns `422` on `page`. `total` is exact
    up to 10,000; beyond that it reads 10,000 with `totalIsBounded: true`.
    To walk every message while new ones arrive, follow `nextCursor`. Pass it
    back as `cursor` until it is `null`. A cursor page carries `perPage`,
    `window`, `nextCursor` and `results` only. Send `from` and `to` to pin a
    cursor walk to one window.

    We audit reads of message content. An export is audited once, with its
    filters and count. We never record the text.

    A key limited to one end user sees only that end user's messages. Messages
    of your own and of your other end users are left out.

    Args:
        direction (list[ListSmsDirectionItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        sort (ListSmsSort | Unset):
        from_ (str | Unset):
        to (str | Unset):
        q (str | Unset):
        status (ListSmsStatus | Unset):
        format_ (ListSmsFormat | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListSmsResponse200
     """


    return (await asyncio_detailed(
        client=client,
direction=direction,
page=page,
per_page=per_page,
cursor=cursor,
sort=sort,
from_=from_,
to=to,
q=q,
status=status,
format_=format_,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )).parsed
