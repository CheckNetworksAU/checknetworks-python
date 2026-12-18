from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_end_user_usage_billed import check_list_end_user_usage_billed
from ...models.list_end_user_usage_billed import ListEndUserUsageBilled
from ...models.list_end_user_usage_response_200 import ListEndUserUsageResponse200
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    end_user: str,
    *,
    billed: ListEndUserUsageBilled | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_billed: str | Unset = UNSET
    if not isinstance(billed, Unset):
        json_billed = billed

    params["billed"] = json_billed

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    params["page"] = page

    params["perPage"] = per_page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/end-users/{end_user}/usage".format(end_user=quote(str(end_user), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListEndUserUsageResponse200 | None:
    if response.status_code == 200:
        response_200 = ListEndUserUsageResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListEndUserUsageResponse200]:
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
    billed: ListEndUserUsageBilled | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListEndUserUsageResponse200]:
    """ List an End User's Own Usage

     >**Required Scope(s):** retail:read

    Lists the usage you rated yourself for one end user, newest usage first.
    Each record says whether it is billed yet. This works only for an
    account that bills its end users.

    Args:
        end_user (str):
        billed (ListEndUserUsageBilled | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListEndUserUsageResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
billed=billed,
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
    end_user: str,
    *,
    client: AuthenticatedClient,
    billed: ListEndUserUsageBilled | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListEndUserUsageResponse200 | None:
    """ List an End User's Own Usage

     >**Required Scope(s):** retail:read

    Lists the usage you rated yourself for one end user, newest usage first.
    Each record says whether it is billed yet. This works only for an
    account that bills its end users.

    Args:
        end_user (str):
        billed (ListEndUserUsageBilled | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListEndUserUsageResponse200
     """


    return sync_detailed(
        end_user=end_user,
client=client,
billed=billed,
from_=from_,
to=to,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    billed: ListEndUserUsageBilled | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListEndUserUsageResponse200]:
    """ List an End User's Own Usage

     >**Required Scope(s):** retail:read

    Lists the usage you rated yourself for one end user, newest usage first.
    Each record says whether it is billed yet. This works only for an
    account that bills its end users.

    Args:
        end_user (str):
        billed (ListEndUserUsageBilled | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListEndUserUsageResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
billed=billed,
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
    end_user: str,
    *,
    client: AuthenticatedClient,
    billed: ListEndUserUsageBilled | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListEndUserUsageResponse200 | None:
    """ List an End User's Own Usage

     >**Required Scope(s):** retail:read

    Lists the usage you rated yourself for one end user, newest usage first.
    Each record says whether it is billed yet. This works only for an
    account that bills its end users.

    Args:
        end_user (str):
        billed (ListEndUserUsageBilled | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListEndUserUsageResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
billed=billed,
from_=from_,
to=to,
page=page,
per_page=per_page,

    )).parsed
