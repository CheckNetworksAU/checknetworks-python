from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_teams_direct_routing_body import UpdateTeamsDirectRoutingBody
from ...models.update_teams_direct_routing_response_200 import UpdateTeamsDirectRoutingResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    label: str,
    *,
    body: UpdateTeamsDirectRoutingBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/teams-direct-routing/{label}".format(label=quote(str(label), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateTeamsDirectRoutingResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateTeamsDirectRoutingResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateTeamsDirectRoutingResponse200]:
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
    body: UpdateTeamsDirectRoutingBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateTeamsDirectRoutingResponse200]:
    """ Change a Teams Direct Routing Service

     >**Required Scope(s):** voice:update

    Changes any of the service's settings, alone or together: its name,
    channel limit and caller ID on forwarded calls; your own `externalRef`
    and `metadata`; its caller ID, call barring, international limit,
    countries, daily spend cap and international daily spend cap, under the
    names a trunk's `PATCH` uses;
    and call recording, as on a trunk. Its SIP settings are the ones
    Microsoft requires, and are not changed here.

    A new `channels` bills from today: an added channel is charged pro rata
    for the rest of the month, and a removed one is credited on your next
    invoice.

    `label` cannot be sent: it is a 422. A label never changes, as the
    service's domains in Microsoft 365 are named by it.

    A service we have cancelled reads as `cancelled`, and this answers 422.
    A request that sends none of these fields is a 422. Every check runs
    before anything is written: when one part is refused, nothing changes.

    Args:
        label (str):
        idempotency_key (str | Unset):
        body (UpdateTeamsDirectRoutingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateTeamsDirectRoutingResponse200]
     """


    kwargs = _get_kwargs(
        label=label,
body=body,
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
    body: UpdateTeamsDirectRoutingBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateTeamsDirectRoutingResponse200 | None:
    """ Change a Teams Direct Routing Service

     >**Required Scope(s):** voice:update

    Changes any of the service's settings, alone or together: its name,
    channel limit and caller ID on forwarded calls; your own `externalRef`
    and `metadata`; its caller ID, call barring, international limit,
    countries, daily spend cap and international daily spend cap, under the
    names a trunk's `PATCH` uses;
    and call recording, as on a trunk. Its SIP settings are the ones
    Microsoft requires, and are not changed here.

    A new `channels` bills from today: an added channel is charged pro rata
    for the rest of the month, and a removed one is credited on your next
    invoice.

    `label` cannot be sent: it is a 422. A label never changes, as the
    service's domains in Microsoft 365 are named by it.

    A service we have cancelled reads as `cancelled`, and this answers 422.
    A request that sends none of these fields is a 422. Every check runs
    before anything is written: when one part is refused, nothing changes.

    Args:
        label (str):
        idempotency_key (str | Unset):
        body (UpdateTeamsDirectRoutingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateTeamsDirectRoutingResponse200
     """


    return sync_detailed(
        label=label,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    label: str,
    *,
    client: AuthenticatedClient,
    body: UpdateTeamsDirectRoutingBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateTeamsDirectRoutingResponse200]:
    """ Change a Teams Direct Routing Service

     >**Required Scope(s):** voice:update

    Changes any of the service's settings, alone or together: its name,
    channel limit and caller ID on forwarded calls; your own `externalRef`
    and `metadata`; its caller ID, call barring, international limit,
    countries, daily spend cap and international daily spend cap, under the
    names a trunk's `PATCH` uses;
    and call recording, as on a trunk. Its SIP settings are the ones
    Microsoft requires, and are not changed here.

    A new `channels` bills from today: an added channel is charged pro rata
    for the rest of the month, and a removed one is credited on your next
    invoice.

    `label` cannot be sent: it is a 422. A label never changes, as the
    service's domains in Microsoft 365 are named by it.

    A service we have cancelled reads as `cancelled`, and this answers 422.
    A request that sends none of these fields is a 422. Every check runs
    before anything is written: when one part is refused, nothing changes.

    Args:
        label (str):
        idempotency_key (str | Unset):
        body (UpdateTeamsDirectRoutingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateTeamsDirectRoutingResponse200]
     """


    kwargs = _get_kwargs(
        label=label,
body=body,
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
    body: UpdateTeamsDirectRoutingBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateTeamsDirectRoutingResponse200 | None:
    """ Change a Teams Direct Routing Service

     >**Required Scope(s):** voice:update

    Changes any of the service's settings, alone or together: its name,
    channel limit and caller ID on forwarded calls; your own `externalRef`
    and `metadata`; its caller ID, call barring, international limit,
    countries, daily spend cap and international daily spend cap, under the
    names a trunk's `PATCH` uses;
    and call recording, as on a trunk. Its SIP settings are the ones
    Microsoft requires, and are not changed here.

    A new `channels` bills from today: an added channel is charged pro rata
    for the rest of the month, and a removed one is credited on your next
    invoice.

    `label` cannot be sent: it is a 422. A label never changes, as the
    service's domains in Microsoft 365 are named by it.

    A service we have cancelled reads as `cancelled`, and this answers 422.
    A request that sends none of these fields is a 422. Every check runs
    before anything is written: when one part is refused, nothing changes.

    Args:
        label (str):
        idempotency_key (str | Unset):
        body (UpdateTeamsDirectRoutingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateTeamsDirectRoutingResponse200
     """


    return (await asyncio_detailed(
        label=label,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
