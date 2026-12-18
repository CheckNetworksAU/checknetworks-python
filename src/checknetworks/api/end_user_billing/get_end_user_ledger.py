from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_end_user_ledger_response_200 import GetEndUserLedgerResponse200
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    end_user: str,
    *,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    params["cursor"] = cursor

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/end-users/{end_user}/ledger".format(end_user=quote(str(end_user), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetEndUserLedgerResponse200 | None:
    if response.status_code == 200:
        response_200 = GetEndUserLedgerResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetEndUserLedgerResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> Response[Error | GetEndUserLedgerResponse200]:
    """ Get an End User's Transactions

     >**Required Scope(s):** retail:read

    Lists every invoice, payment, credit note and adjustment on the end
    user's account between `from` and `to`, oldest first. The dates are on
    your calendar. You also get the opening, running and closing balance.
    The range defaults to the first of the month two months back, up to
    today. The list pages by cursor. Pass `nextCursor` back as `cursor`
    until it is `null`.

    One request covers at most 12 months. `to` can be up to 12 months after
    `from`, so 1 January to the next 1 January is the longest. A longer
    range answers 400. Ask for it a year at a time.

    Args:
        end_user (str):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEndUserLedgerResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
from_=from_,
to=to,
cursor=cursor,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> Error | GetEndUserLedgerResponse200 | None:
    """ Get an End User's Transactions

     >**Required Scope(s):** retail:read

    Lists every invoice, payment, credit note and adjustment on the end
    user's account between `from` and `to`, oldest first. The dates are on
    your calendar. You also get the opening, running and closing balance.
    The range defaults to the first of the month two months back, up to
    today. The list pages by cursor. Pass `nextCursor` back as `cursor`
    until it is `null`.

    One request covers at most 12 months. `to` can be up to 12 months after
    `from`, so 1 January to the next 1 January is the longest. A longer
    range answers 400. Ask for it a year at a time.

    Args:
        end_user (str):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEndUserLedgerResponse200
     """


    return sync_detailed(
        end_user=end_user,
client=client,
from_=from_,
to=to,
cursor=cursor,
limit=limit,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> Response[Error | GetEndUserLedgerResponse200]:
    """ Get an End User's Transactions

     >**Required Scope(s):** retail:read

    Lists every invoice, payment, credit note and adjustment on the end
    user's account between `from` and `to`, oldest first. The dates are on
    your calendar. You also get the opening, running and closing balance.
    The range defaults to the first of the month two months back, up to
    today. The list pages by cursor. Pass `nextCursor` back as `cursor`
    until it is `null`.

    One request covers at most 12 months. `to` can be up to 12 months after
    `from`, so 1 January to the next 1 January is the longest. A longer
    range answers 400. Ask for it a year at a time.

    Args:
        end_user (str):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEndUserLedgerResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
from_=from_,
to=to,
cursor=cursor,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> Error | GetEndUserLedgerResponse200 | None:
    """ Get an End User's Transactions

     >**Required Scope(s):** retail:read

    Lists every invoice, payment, credit note and adjustment on the end
    user's account between `from` and `to`, oldest first. The dates are on
    your calendar. You also get the opening, running and closing balance.
    The range defaults to the first of the month two months back, up to
    today. The list pages by cursor. Pass `nextCursor` back as `cursor`
    until it is `null`.

    One request covers at most 12 months. `to` can be up to 12 months after
    `from`, so 1 January to the next 1 January is the longest. A longer
    range answers 400. Ask for it a year at a time.

    Args:
        end_user (str):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEndUserLedgerResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
from_=from_,
to=to,
cursor=cursor,
limit=limit,

    )).parsed
