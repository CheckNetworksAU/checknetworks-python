from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_account_notices_response_200 import ListAccountNoticesResponse200
from ...models.list_account_notices_status import check_list_account_notices_status
from ...models.list_account_notices_status import ListAccountNoticesStatus
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    status: ListAccountNoticesStatus | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["from"] = from_

    params["to"] = to

    params["kind"] = kind

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["endUser"] = end_user

    params["page"] = page

    params["perPage"] = per_page

    params["cursor"] = cursor


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/notices",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListAccountNoticesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListAccountNoticesResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListAccountNoticesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    status: ListAccountNoticesStatus | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,

) -> Response[Error | ListAccountNoticesResponse200]:
    """ List Notices Sent

     >**Required Scope(s):** account:read

    Returns every notice we sent you and your end users, newest first, with
    what happened to each. That covers invoices, statements, payment notices,
    overdue and suspension warnings, outage notices and others. Use it to
    answer "I never got that notice". It shows whether the notice went, to
    which address, and whether it bounced.

    Page as with every list, by `page` or by cursor. To use the cursor, pass
    the `nextCursor` of one page as `cursor` for the next. A notice sent while
    you walk by cursor never shifts a row into or out of a page. `nextCursor`
    is null on the last page.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        kind (str | Unset):
        status (ListAccountNoticesStatus | Unset):
        end_user (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAccountNoticesResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
kind=kind,
status=status,
end_user=end_user,
page=page,
per_page=per_page,
cursor=cursor,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    status: ListAccountNoticesStatus | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,

) -> Error | ListAccountNoticesResponse200 | None:
    """ List Notices Sent

     >**Required Scope(s):** account:read

    Returns every notice we sent you and your end users, newest first, with
    what happened to each. That covers invoices, statements, payment notices,
    overdue and suspension warnings, outage notices and others. Use it to
    answer "I never got that notice". It shows whether the notice went, to
    which address, and whether it bounced.

    Page as with every list, by `page` or by cursor. To use the cursor, pass
    the `nextCursor` of one page as `cursor` for the next. A notice sent while
    you walk by cursor never shifts a row into or out of a page. `nextCursor`
    is null on the last page.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        kind (str | Unset):
        status (ListAccountNoticesStatus | Unset):
        end_user (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAccountNoticesResponse200
     """


    return sync_detailed(
        client=client,
from_=from_,
to=to,
kind=kind,
status=status,
end_user=end_user,
page=page,
per_page=per_page,
cursor=cursor,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    status: ListAccountNoticesStatus | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,

) -> Response[Error | ListAccountNoticesResponse200]:
    """ List Notices Sent

     >**Required Scope(s):** account:read

    Returns every notice we sent you and your end users, newest first, with
    what happened to each. That covers invoices, statements, payment notices,
    overdue and suspension warnings, outage notices and others. Use it to
    answer "I never got that notice". It shows whether the notice went, to
    which address, and whether it bounced.

    Page as with every list, by `page` or by cursor. To use the cursor, pass
    the `nextCursor` of one page as `cursor` for the next. A notice sent while
    you walk by cursor never shifts a row into or out of a page. `nextCursor`
    is null on the last page.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        kind (str | Unset):
        status (ListAccountNoticesStatus | Unset):
        end_user (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAccountNoticesResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
kind=kind,
status=status,
end_user=end_user,
page=page,
per_page=per_page,
cursor=cursor,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    status: ListAccountNoticesStatus | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,

) -> Error | ListAccountNoticesResponse200 | None:
    """ List Notices Sent

     >**Required Scope(s):** account:read

    Returns every notice we sent you and your end users, newest first, with
    what happened to each. That covers invoices, statements, payment notices,
    overdue and suspension warnings, outage notices and others. Use it to
    answer "I never got that notice". It shows whether the notice went, to
    which address, and whether it bounced.

    Page as with every list, by `page` or by cursor. To use the cursor, pass
    the `nextCursor` of one page as `cursor` for the next. A notice sent while
    you walk by cursor never shifts a row into or out of a page. `nextCursor`
    is null on the last page.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        kind (str | Unset):
        status (ListAccountNoticesStatus | Unset):
        end_user (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAccountNoticesResponse200
     """


    return (await asyncio_detailed(
        client=client,
from_=from_,
to=to,
kind=kind,
status=status,
end_user=end_user,
page=page,
per_page=per_page,
cursor=cursor,

    )).parsed
