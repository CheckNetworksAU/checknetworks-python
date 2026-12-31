from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_account_audit_log_response_200 import GetAccountAuditLogResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    action: str | Unset = UNSET,
    actor: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    q: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["from"] = from_

    params["to"] = to

    params["action"] = action

    params["actor"] = actor

    params["page"] = page

    params["perPage"] = per_page

    params["cursor"] = cursor

    params["q"] = q

    params["createdFrom"] = created_from

    params["createdTo"] = created_to


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/audit-log",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetAccountAuditLogResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAccountAuditLogResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetAccountAuditLogResponse200]:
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
    action: str | Unset = UNSET,
    actor: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    q: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Response[Error | GetAccountAuditLogResponse200]:
    """ List the Audit Log

     Returns your account's audit trail, newest first. It shows what your
    portal users did and what your API keys did, named by the key. It shows
    what each OAuth app you connected did on your account. Those entries show
    as `apiKey`, named by the app, and appear only on your account's trail. It
    also shows what our support staff did on your behalf, and the changes our
    staff made to your account's settings, credit and contacts. Those show as
    `Support`, with no name, email or IP address. The entries are the same as
    the portal's Audit Log page. Use them to feed a security log system.
    Entries about family violence safety records need `safety:read` on the
    key too. A key without it doesn't get them.

    Page with `page`, or follow `nextCursor` by passing it back as `cursor`
    until it is `null`. Following the cursor reads every entry exactly once
    while new ones are written. A cursor page carries `perPage`, `nextCursor`
    and `results` only. `q` searches the action key and the IP address.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        action (str | Unset):
        actor (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        q (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountAuditLogResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
action=action,
actor=actor,
page=page,
per_page=per_page,
cursor=cursor,
q=q,
created_from=created_from,
created_to=created_to,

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
    action: str | Unset = UNSET,
    actor: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    q: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Error | GetAccountAuditLogResponse200 | None:
    """ List the Audit Log

     Returns your account's audit trail, newest first. It shows what your
    portal users did and what your API keys did, named by the key. It shows
    what each OAuth app you connected did on your account. Those entries show
    as `apiKey`, named by the app, and appear only on your account's trail. It
    also shows what our support staff did on your behalf, and the changes our
    staff made to your account's settings, credit and contacts. Those show as
    `Support`, with no name, email or IP address. The entries are the same as
    the portal's Audit Log page. Use them to feed a security log system.
    Entries about family violence safety records need `safety:read` on the
    key too. A key without it doesn't get them.

    Page with `page`, or follow `nextCursor` by passing it back as `cursor`
    until it is `null`. Following the cursor reads every entry exactly once
    while new ones are written. A cursor page carries `perPage`, `nextCursor`
    and `results` only. `q` searches the action key and the IP address.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        action (str | Unset):
        actor (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        q (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountAuditLogResponse200
     """


    return sync_detailed(
        client=client,
from_=from_,
to=to,
action=action,
actor=actor,
page=page,
per_page=per_page,
cursor=cursor,
q=q,
created_from=created_from,
created_to=created_to,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    action: str | Unset = UNSET,
    actor: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    q: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Response[Error | GetAccountAuditLogResponse200]:
    """ List the Audit Log

     Returns your account's audit trail, newest first. It shows what your
    portal users did and what your API keys did, named by the key. It shows
    what each OAuth app you connected did on your account. Those entries show
    as `apiKey`, named by the app, and appear only on your account's trail. It
    also shows what our support staff did on your behalf, and the changes our
    staff made to your account's settings, credit and contacts. Those show as
    `Support`, with no name, email or IP address. The entries are the same as
    the portal's Audit Log page. Use them to feed a security log system.
    Entries about family violence safety records need `safety:read` on the
    key too. A key without it doesn't get them.

    Page with `page`, or follow `nextCursor` by passing it back as `cursor`
    until it is `null`. Following the cursor reads every entry exactly once
    while new ones are written. A cursor page carries `perPage`, `nextCursor`
    and `results` only. `q` searches the action key and the IP address.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        action (str | Unset):
        actor (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        q (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountAuditLogResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
action=action,
actor=actor,
page=page,
per_page=per_page,
cursor=cursor,
q=q,
created_from=created_from,
created_to=created_to,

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
    action: str | Unset = UNSET,
    actor: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    q: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Error | GetAccountAuditLogResponse200 | None:
    """ List the Audit Log

     Returns your account's audit trail, newest first. It shows what your
    portal users did and what your API keys did, named by the key. It shows
    what each OAuth app you connected did on your account. Those entries show
    as `apiKey`, named by the app, and appear only on your account's trail. It
    also shows what our support staff did on your behalf, and the changes our
    staff made to your account's settings, credit and contacts. Those show as
    `Support`, with no name, email or IP address. The entries are the same as
    the portal's Audit Log page. Use them to feed a security log system.
    Entries about family violence safety records need `safety:read` on the
    key too. A key without it doesn't get them.

    Page with `page`, or follow `nextCursor` by passing it back as `cursor`
    until it is `null`. Following the cursor reads every entry exactly once
    while new ones are written. A cursor page carries `perPage`, `nextCursor`
    and `results` only. `q` searches the action key and the IP address.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        action (str | Unset):
        actor (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        q (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountAuditLogResponse200
     """


    return (await asyncio_detailed(
        client=client,
from_=from_,
to=to,
action=action,
actor=actor,
page=page,
per_page=per_page,
cursor=cursor,
q=q,
created_from=created_from,
created_to=created_to,

    )).parsed
