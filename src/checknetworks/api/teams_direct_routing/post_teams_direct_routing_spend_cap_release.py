from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_teams_direct_routing_spend_cap_release_response_200 import PostTeamsDirectRoutingSpendCapReleaseResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    label: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/teams-direct-routing/{label}/spend-cap/release".format(label=quote(str(label), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostTeamsDirectRoutingSpendCapReleaseResponse200 | None:
    if response.status_code == 200:
        response_200 = PostTeamsDirectRoutingSpendCapReleaseResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostTeamsDirectRoutingSpendCapReleaseResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    label: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostTeamsDirectRoutingSpendCapReleaseResponse200]:
    """ Release a Teams Direct Routing Service's Spend Cap Hold

     >**Required Scope(s):** voice:update

    Lifts the hold on a service that reached its daily spend cap. Its
    outbound calls then connect again now, rather than at midnight Brisbane
    time. The service runs for the rest of the day at the same cap. Changing
    the cap arms it again. Raising `dailySpendCapExGst` above
    `spendTodayExGst` also lifts the hold. A service that is not held is a
    422. The hold never stopped 000 or inbound calls.

    Args:
        label (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostTeamsDirectRoutingSpendCapReleaseResponse200]
     """


    kwargs = _get_kwargs(
        label=label,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    label: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostTeamsDirectRoutingSpendCapReleaseResponse200 | None:
    """ Release a Teams Direct Routing Service's Spend Cap Hold

     >**Required Scope(s):** voice:update

    Lifts the hold on a service that reached its daily spend cap. Its
    outbound calls then connect again now, rather than at midnight Brisbane
    time. The service runs for the rest of the day at the same cap. Changing
    the cap arms it again. Raising `dailySpendCapExGst` above
    `spendTodayExGst` also lifts the hold. A service that is not held is a
    422. The hold never stopped 000 or inbound calls.

    Args:
        label (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostTeamsDirectRoutingSpendCapReleaseResponse200
     """


    return sync_detailed(
        label=label,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    label: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostTeamsDirectRoutingSpendCapReleaseResponse200]:
    """ Release a Teams Direct Routing Service's Spend Cap Hold

     >**Required Scope(s):** voice:update

    Lifts the hold on a service that reached its daily spend cap. Its
    outbound calls then connect again now, rather than at midnight Brisbane
    time. The service runs for the rest of the day at the same cap. Changing
    the cap arms it again. Raising `dailySpendCapExGst` above
    `spendTodayExGst` also lifts the hold. A service that is not held is a
    422. The hold never stopped 000 or inbound calls.

    Args:
        label (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostTeamsDirectRoutingSpendCapReleaseResponse200]
     """


    kwargs = _get_kwargs(
        label=label,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    label: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostTeamsDirectRoutingSpendCapReleaseResponse200 | None:
    """ Release a Teams Direct Routing Service's Spend Cap Hold

     >**Required Scope(s):** voice:update

    Lifts the hold on a service that reached its daily spend cap. Its
    outbound calls then connect again now, rather than at midnight Brisbane
    time. The service runs for the rest of the day at the same cap. Changing
    the cap arms it again. Raising `dailySpendCapExGst` above
    `spendTodayExGst` also lifts the hold. A service that is not held is a
    422. The hold never stopped 000 or inbound calls.

    Args:
        label (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostTeamsDirectRoutingSpendCapReleaseResponse200
     """


    return (await asyncio_detailed(
        label=label,
client=client,
idempotency_key=idempotency_key,

    )).parsed
