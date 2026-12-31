from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_end_user_spend_response_200 import GetEndUserSpendResponse200
from typing import cast



def _get_kwargs(
    end_user: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/end-users/{end_user}/spend".format(end_user=quote(str(end_user), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetEndUserSpendResponse200 | None:
    if response.status_code == 200:
        response_200 = GetEndUserSpendResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetEndUserSpendResponse200]:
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

) -> Response[Error | GetEndUserSpendResponse200]:
    """ Get End User Spend

     >**Required Scope(s):** retail:read

    Returns how much of the monthly spend limit you set on an end user is
    used this billing period, `periodStart` to `periodEnd`. That is the
    calendar month, or runs from their billing day when that is not the 1st.
    `month` is the month `periodStart` is in. You get the limit, the amount spent so far with and
    without GST, the per cent, and the alert tiers already reached. The
    amount spent is the end user's next invoice so far, calls, SMS and other
    usage included, worked out every hour (`workedOutAt`). `usageExcluded` is
    true while some usage has no price yet. Their spend alert emails and your
    portal show the same figure. Once the period's invoice is issued, the
    estimate starts again from nothing.

    An end user with no limit answers `result: null`. Set the limit on the
    end user. `endUser.spendThreshold` tells you as each tier is reached.

    Args:
        end_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEndUserSpendResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetEndUserSpendResponse200 | None:
    """ Get End User Spend

     >**Required Scope(s):** retail:read

    Returns how much of the monthly spend limit you set on an end user is
    used this billing period, `periodStart` to `periodEnd`. That is the
    calendar month, or runs from their billing day when that is not the 1st.
    `month` is the month `periodStart` is in. You get the limit, the amount spent so far with and
    without GST, the per cent, and the alert tiers already reached. The
    amount spent is the end user's next invoice so far, calls, SMS and other
    usage included, worked out every hour (`workedOutAt`). `usageExcluded` is
    true while some usage has no price yet. Their spend alert emails and your
    portal show the same figure. Once the period's invoice is issued, the
    estimate starts again from nothing.

    An end user with no limit answers `result: null`. Set the limit on the
    end user. `endUser.spendThreshold` tells you as each tier is reached.

    Args:
        end_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEndUserSpendResponse200
     """


    return sync_detailed(
        end_user=end_user,
client=client,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetEndUserSpendResponse200]:
    """ Get End User Spend

     >**Required Scope(s):** retail:read

    Returns how much of the monthly spend limit you set on an end user is
    used this billing period, `periodStart` to `periodEnd`. That is the
    calendar month, or runs from their billing day when that is not the 1st.
    `month` is the month `periodStart` is in. You get the limit, the amount spent so far with and
    without GST, the per cent, and the alert tiers already reached. The
    amount spent is the end user's next invoice so far, calls, SMS and other
    usage included, worked out every hour (`workedOutAt`). `usageExcluded` is
    true while some usage has no price yet. Their spend alert emails and your
    portal show the same figure. Once the period's invoice is issued, the
    estimate starts again from nothing.

    An end user with no limit answers `result: null`. Set the limit on the
    end user. `endUser.spendThreshold` tells you as each tier is reached.

    Args:
        end_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEndUserSpendResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetEndUserSpendResponse200 | None:
    """ Get End User Spend

     >**Required Scope(s):** retail:read

    Returns how much of the monthly spend limit you set on an end user is
    used this billing period, `periodStart` to `periodEnd`. That is the
    calendar month, or runs from their billing day when that is not the 1st.
    `month` is the month `periodStart` is in. You get the limit, the amount spent so far with and
    without GST, the per cent, and the alert tiers already reached. The
    amount spent is the end user's next invoice so far, calls, SMS and other
    usage included, worked out every hour (`workedOutAt`). `usageExcluded` is
    true while some usage has no price yet. Their spend alert emails and your
    portal show the same figure. Once the period's invoice is issued, the
    estimate starts again from nothing.

    An end user with no limit answers `result: null`. Set the limit on the
    end user. `endUser.spendThreshold` tells you as each tier is reached.

    Args:
        end_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEndUserSpendResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,

    )).parsed
