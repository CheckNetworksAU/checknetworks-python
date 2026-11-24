from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_watch_event_types_response_200 import ListWatchEventTypesResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/watch/event-types",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ListWatchEventTypesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListWatchEventTypesResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ListWatchEventTypesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | ListWatchEventTypesResponse200]:
    """ List Watchable Event Types

     >**Required Scope(s):** watch:read

    The values `eventTypes` accepts when creating a watch, with the labels that
    appear in the notification emails.

    Fetch this rather than hardcoding a list — it grows as we support more of
    what the carriers send, and a value that is not on it is rejected.

    ### Each event names what it applies to

    Which events exist depends on the kind of thing the watch is on, so each
    item carries a `referenceType`, the same value the watch itself reports
    back to you. The items are in the shape `GET /webhooks/event-types` uses.
    An order's events are the carrier's own, finer-grained
    lifecycle; an appointment, a service and an outage each carry the events
    the corresponding webhook carries, spelled identically, so the emailed and
    the pushed version of one happening never go by two different names.

    You do not have to match the `referenceType` yourself: send whatever you want to hear
    about, and anything that cannot happen to that reference simply never
    fires.

    Not everything we record is offered here. Telemetry and internal
    bookkeeping events are excluded because they say nothing about the progress
    of what you are watching.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListWatchEventTypesResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,

) -> Error | ListWatchEventTypesResponse200 | None:
    """ List Watchable Event Types

     >**Required Scope(s):** watch:read

    The values `eventTypes` accepts when creating a watch, with the labels that
    appear in the notification emails.

    Fetch this rather than hardcoding a list — it grows as we support more of
    what the carriers send, and a value that is not on it is rejected.

    ### Each event names what it applies to

    Which events exist depends on the kind of thing the watch is on, so each
    item carries a `referenceType`, the same value the watch itself reports
    back to you. The items are in the shape `GET /webhooks/event-types` uses.
    An order's events are the carrier's own, finer-grained
    lifecycle; an appointment, a service and an outage each carry the events
    the corresponding webhook carries, spelled identically, so the emailed and
    the pushed version of one happening never go by two different names.

    You do not have to match the `referenceType` yourself: send whatever you want to hear
    about, and anything that cannot happen to that reference simply never
    fires.

    Not everything we record is offered here. Telemetry and internal
    bookkeeping events are excluded because they say nothing about the progress
    of what you are watching.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListWatchEventTypesResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | ListWatchEventTypesResponse200]:
    """ List Watchable Event Types

     >**Required Scope(s):** watch:read

    The values `eventTypes` accepts when creating a watch, with the labels that
    appear in the notification emails.

    Fetch this rather than hardcoding a list — it grows as we support more of
    what the carriers send, and a value that is not on it is rejected.

    ### Each event names what it applies to

    Which events exist depends on the kind of thing the watch is on, so each
    item carries a `referenceType`, the same value the watch itself reports
    back to you. The items are in the shape `GET /webhooks/event-types` uses.
    An order's events are the carrier's own, finer-grained
    lifecycle; an appointment, a service and an outage each carry the events
    the corresponding webhook carries, spelled identically, so the emailed and
    the pushed version of one happening never go by two different names.

    You do not have to match the `referenceType` yourself: send whatever you want to hear
    about, and anything that cannot happen to that reference simply never
    fires.

    Not everything we record is offered here. Telemetry and internal
    bookkeeping events are excluded because they say nothing about the progress
    of what you are watching.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListWatchEventTypesResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,

) -> Error | ListWatchEventTypesResponse200 | None:
    """ List Watchable Event Types

     >**Required Scope(s):** watch:read

    The values `eventTypes` accepts when creating a watch, with the labels that
    appear in the notification emails.

    Fetch this rather than hardcoding a list — it grows as we support more of
    what the carriers send, and a value that is not on it is rejected.

    ### Each event names what it applies to

    Which events exist depends on the kind of thing the watch is on, so each
    item carries a `referenceType`, the same value the watch itself reports
    back to you. The items are in the shape `GET /webhooks/event-types` uses.
    An order's events are the carrier's own, finer-grained
    lifecycle; an appointment, a service and an outage each carry the events
    the corresponding webhook carries, spelled identically, so the emailed and
    the pushed version of one happening never go by two different names.

    You do not have to match the `referenceType` yourself: send whatever you want to hear
    about, and anything that cannot happen to that reference simply never
    fires.

    Not everything we record is offered here. Telemetry and internal
    bookkeeping events are excluded because they say nothing about the progress
    of what you are watching.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListWatchEventTypesResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
