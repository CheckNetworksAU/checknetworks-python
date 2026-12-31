from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.summarise_cdrs_direction import check_summarise_cdrs_direction
from ...models.summarise_cdrs_direction import SummariseCdrsDirection
from ...models.summarise_cdrs_disposition import check_summarise_cdrs_disposition
from ...models.summarise_cdrs_disposition import SummariseCdrsDisposition
from ...models.summarise_cdrs_period import check_summarise_cdrs_period
from ...models.summarise_cdrs_period import SummariseCdrsPeriod
from ...models.summarise_cdrs_response_200 import SummariseCdrsResponse200
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    period: SummariseCdrsPeriod | Unset = UNSET,
    trunk: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    direction: SummariseCdrsDirection | Unset = UNSET,
    disposition: SummariseCdrsDisposition | Unset = UNSET,
    invoice: str | Unset = UNSET,
    q: str | Unset = UNSET,
    brand: str | Unset = UNSET,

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

    json_period: str | Unset = UNSET
    if not isinstance(period, Unset):
        json_period = period

    params["period"] = json_period

    params["trunk"] = trunk

    params["endUser"] = end_user

    json_direction: str | Unset = UNSET
    if not isinstance(direction, Unset):
        json_direction = direction

    params["direction"] = json_direction

    json_disposition: str | Unset = UNSET
    if not isinstance(disposition, Unset):
        json_disposition = disposition

    params["disposition"] = json_disposition

    params["invoice"] = invoice

    params["q"] = q

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/voice/cdrs/summary",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SummariseCdrsResponse200 | None:
    if response.status_code == 200:
        response_200 = SummariseCdrsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SummariseCdrsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    period: SummariseCdrsPeriod | Unset = UNSET,
    trunk: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    direction: SummariseCdrsDirection | Unset = UNSET,
    disposition: SummariseCdrsDisposition | Unset = UNSET,
    invoice: str | Unset = UNSET,
    q: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | SummariseCdrsResponse200]:
    """ Summarise Calls

     >**Required Scope(s):** voice:read

    Returns the figures the portal's call history shows above its table. They
    cover the same window and filters as `GET /voice/cdrs`. You get calls,
    answered calls, minutes, cost, answer rate and average call length.

    It reaches back 13 months, as the list does: a `from`, or an `invoice`
    whose period starts, before the first day of the month 13 months ago is
    `422` on `from`. Use `POST /exports` with `type: cdrs` for older calls.

    Args:
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        period (SummariseCdrsPeriod | Unset):
        trunk (str | Unset):
        end_user (str | Unset):
        direction (SummariseCdrsDirection | Unset):
        disposition (SummariseCdrsDisposition | Unset):
        invoice (str | Unset):
        q (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SummariseCdrsResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
period=period,
trunk=trunk,
end_user=end_user,
direction=direction,
disposition=disposition,
invoice=invoice,
q=q,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    period: SummariseCdrsPeriod | Unset = UNSET,
    trunk: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    direction: SummariseCdrsDirection | Unset = UNSET,
    disposition: SummariseCdrsDisposition | Unset = UNSET,
    invoice: str | Unset = UNSET,
    q: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | SummariseCdrsResponse200 | None:
    """ Summarise Calls

     >**Required Scope(s):** voice:read

    Returns the figures the portal's call history shows above its table. They
    cover the same window and filters as `GET /voice/cdrs`. You get calls,
    answered calls, minutes, cost, answer rate and average call length.

    It reaches back 13 months, as the list does: a `from`, or an `invoice`
    whose period starts, before the first day of the month 13 months ago is
    `422` on `from`. Use `POST /exports` with `type: cdrs` for older calls.

    Args:
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        period (SummariseCdrsPeriod | Unset):
        trunk (str | Unset):
        end_user (str | Unset):
        direction (SummariseCdrsDirection | Unset):
        disposition (SummariseCdrsDisposition | Unset):
        invoice (str | Unset):
        q (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SummariseCdrsResponse200
     """


    return sync_detailed(
        client=client,
from_=from_,
to=to,
period=period,
trunk=trunk,
end_user=end_user,
direction=direction,
disposition=disposition,
invoice=invoice,
q=q,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    period: SummariseCdrsPeriod | Unset = UNSET,
    trunk: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    direction: SummariseCdrsDirection | Unset = UNSET,
    disposition: SummariseCdrsDisposition | Unset = UNSET,
    invoice: str | Unset = UNSET,
    q: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | SummariseCdrsResponse200]:
    """ Summarise Calls

     >**Required Scope(s):** voice:read

    Returns the figures the portal's call history shows above its table. They
    cover the same window and filters as `GET /voice/cdrs`. You get calls,
    answered calls, minutes, cost, answer rate and average call length.

    It reaches back 13 months, as the list does: a `from`, or an `invoice`
    whose period starts, before the first day of the month 13 months ago is
    `422` on `from`. Use `POST /exports` with `type: cdrs` for older calls.

    Args:
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        period (SummariseCdrsPeriod | Unset):
        trunk (str | Unset):
        end_user (str | Unset):
        direction (SummariseCdrsDirection | Unset):
        disposition (SummariseCdrsDisposition | Unset):
        invoice (str | Unset):
        q (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SummariseCdrsResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
period=period,
trunk=trunk,
end_user=end_user,
direction=direction,
disposition=disposition,
invoice=invoice,
q=q,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    period: SummariseCdrsPeriod | Unset = UNSET,
    trunk: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    direction: SummariseCdrsDirection | Unset = UNSET,
    disposition: SummariseCdrsDisposition | Unset = UNSET,
    invoice: str | Unset = UNSET,
    q: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | SummariseCdrsResponse200 | None:
    """ Summarise Calls

     >**Required Scope(s):** voice:read

    Returns the figures the portal's call history shows above its table. They
    cover the same window and filters as `GET /voice/cdrs`. You get calls,
    answered calls, minutes, cost, answer rate and average call length.

    It reaches back 13 months, as the list does: a `from`, or an `invoice`
    whose period starts, before the first day of the month 13 months ago is
    `422` on `from`. Use `POST /exports` with `type: cdrs` for older calls.

    Args:
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        period (SummariseCdrsPeriod | Unset):
        trunk (str | Unset):
        end_user (str | Unset):
        direction (SummariseCdrsDirection | Unset):
        disposition (SummariseCdrsDisposition | Unset):
        invoice (str | Unset):
        q (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SummariseCdrsResponse200
     """


    return (await asyncio_detailed(
        client=client,
from_=from_,
to=to,
period=period,
trunk=trunk,
end_user=end_user,
direction=direction,
disposition=disposition,
invoice=invoice,
q=q,
brand=brand,

    )).parsed
