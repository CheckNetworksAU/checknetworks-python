from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_watch_body import CreateWatchBody
from ...models.create_watch_response_200 import CreateWatchResponse200
from ...models.create_watch_response_201 import CreateWatchResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateWatchBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/watch",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateWatchResponse200 | CreateWatchResponse201 | Error | None:
    if response.status_code == 200:
        response_200 = CreateWatchResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 201:
        response_201 = CreateWatchResponse201.from_dict(response.json())



        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateWatchResponse200 | CreateWatchResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateWatchBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateWatchResponse200 | CreateWatchResponse201 | Error]:
    """ Create Watch

     >**Required Scope(s):** watch:create

    Starts watching a reference. We email every address on the watch as
    updates arrive. You get **one email per event**, never a batched digest,
    and never twice for the same event.

    ### One watch per reference

    Posting a reference you already watch **replaces** that watch's addresses
    rather than creating a second watch. It also re-enables the watch if you
    had removed it. The call is therefore safe to repeat. It answers `201`
    when it created a watch and `200` when it replaced one. To change a watch
    you already hold, `PATCH /watch/{watchId}` is the direct way.

    An account can have at most 250 active watches.

    ### Where the emails go

    `emails` is optional. Omit it and we use your account's default
    notification address, which is what an integration usually wants because
    an API client has no address of its own. If your account has no default
    notification address and you omit `emails`, we reject the request rather
    than create a watch that could never deliver anything.

    ### Which updates you get

    `eventTypes` is optional. Omit it, or send `null`, and you are told about
    everything. That is the default. Send a list to narrow it down.
    `GET /watch/event-types` returns the values you can use, with the labels
    that appear in the emails.

    Like `emails`, the list **replaces** what the watch had rather than adding
    to it. Re-posting without `eventTypes` puts a watch back to every event.

    ### What you may watch

    You can watch four kinds of thing, all through this one field. We work
    out which kind from the reference and tell you in `referenceType` on the
    response:

    * an **order**, by the carrier's reference or ours;
    * a technician **appointment**, by its carrier reference;
    * a **service**, by its carrier service id or a trunk's SIP username, or
      an interconnect by its `id` (`referenceType` is `service`), for
      `interconnect.down` and `interconnect.up`, or an IP transit service
      by its `id`, for `service.*` and its session and link events
      (`transit.sessionDown`, `transit.sessionUp`, `transit.linkDown`,
      `transit.linkUp`). A data service's watch also hears
      `service.offline` and `service.online` while your offline alerts are
      on;
    * an **outage**, by its register reference.

    The reference must belong to your account. Anything else answers `404`,
    including a reference that exists on another account. A `404` here never
    confirms whether something exists.

    An outage counts as yours when it affects services you hold. We decide
    that the same way `GET /outages` decides what to show you. You can watch
    exactly the outages you can already read, and no others.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateWatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateWatchResponse200 | CreateWatchResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: CreateWatchBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateWatchResponse200 | CreateWatchResponse201 | Error | None:
    """ Create Watch

     >**Required Scope(s):** watch:create

    Starts watching a reference. We email every address on the watch as
    updates arrive. You get **one email per event**, never a batched digest,
    and never twice for the same event.

    ### One watch per reference

    Posting a reference you already watch **replaces** that watch's addresses
    rather than creating a second watch. It also re-enables the watch if you
    had removed it. The call is therefore safe to repeat. It answers `201`
    when it created a watch and `200` when it replaced one. To change a watch
    you already hold, `PATCH /watch/{watchId}` is the direct way.

    An account can have at most 250 active watches.

    ### Where the emails go

    `emails` is optional. Omit it and we use your account's default
    notification address, which is what an integration usually wants because
    an API client has no address of its own. If your account has no default
    notification address and you omit `emails`, we reject the request rather
    than create a watch that could never deliver anything.

    ### Which updates you get

    `eventTypes` is optional. Omit it, or send `null`, and you are told about
    everything. That is the default. Send a list to narrow it down.
    `GET /watch/event-types` returns the values you can use, with the labels
    that appear in the emails.

    Like `emails`, the list **replaces** what the watch had rather than adding
    to it. Re-posting without `eventTypes` puts a watch back to every event.

    ### What you may watch

    You can watch four kinds of thing, all through this one field. We work
    out which kind from the reference and tell you in `referenceType` on the
    response:

    * an **order**, by the carrier's reference or ours;
    * a technician **appointment**, by its carrier reference;
    * a **service**, by its carrier service id or a trunk's SIP username, or
      an interconnect by its `id` (`referenceType` is `service`), for
      `interconnect.down` and `interconnect.up`, or an IP transit service
      by its `id`, for `service.*` and its session and link events
      (`transit.sessionDown`, `transit.sessionUp`, `transit.linkDown`,
      `transit.linkUp`). A data service's watch also hears
      `service.offline` and `service.online` while your offline alerts are
      on;
    * an **outage**, by its register reference.

    The reference must belong to your account. Anything else answers `404`,
    including a reference that exists on another account. A `404` here never
    confirms whether something exists.

    An outage counts as yours when it affects services you hold. We decide
    that the same way `GET /outages` decides what to show you. You can watch
    exactly the outages you can already read, and no others.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateWatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateWatchResponse200 | CreateWatchResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateWatchBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateWatchResponse200 | CreateWatchResponse201 | Error]:
    """ Create Watch

     >**Required Scope(s):** watch:create

    Starts watching a reference. We email every address on the watch as
    updates arrive. You get **one email per event**, never a batched digest,
    and never twice for the same event.

    ### One watch per reference

    Posting a reference you already watch **replaces** that watch's addresses
    rather than creating a second watch. It also re-enables the watch if you
    had removed it. The call is therefore safe to repeat. It answers `201`
    when it created a watch and `200` when it replaced one. To change a watch
    you already hold, `PATCH /watch/{watchId}` is the direct way.

    An account can have at most 250 active watches.

    ### Where the emails go

    `emails` is optional. Omit it and we use your account's default
    notification address, which is what an integration usually wants because
    an API client has no address of its own. If your account has no default
    notification address and you omit `emails`, we reject the request rather
    than create a watch that could never deliver anything.

    ### Which updates you get

    `eventTypes` is optional. Omit it, or send `null`, and you are told about
    everything. That is the default. Send a list to narrow it down.
    `GET /watch/event-types` returns the values you can use, with the labels
    that appear in the emails.

    Like `emails`, the list **replaces** what the watch had rather than adding
    to it. Re-posting without `eventTypes` puts a watch back to every event.

    ### What you may watch

    You can watch four kinds of thing, all through this one field. We work
    out which kind from the reference and tell you in `referenceType` on the
    response:

    * an **order**, by the carrier's reference or ours;
    * a technician **appointment**, by its carrier reference;
    * a **service**, by its carrier service id or a trunk's SIP username, or
      an interconnect by its `id` (`referenceType` is `service`), for
      `interconnect.down` and `interconnect.up`, or an IP transit service
      by its `id`, for `service.*` and its session and link events
      (`transit.sessionDown`, `transit.sessionUp`, `transit.linkDown`,
      `transit.linkUp`). A data service's watch also hears
      `service.offline` and `service.online` while your offline alerts are
      on;
    * an **outage**, by its register reference.

    The reference must belong to your account. Anything else answers `404`,
    including a reference that exists on another account. A `404` here never
    confirms whether something exists.

    An outage counts as yours when it affects services you hold. We decide
    that the same way `GET /outages` decides what to show you. You can watch
    exactly the outages you can already read, and no others.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateWatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateWatchResponse200 | CreateWatchResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateWatchBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateWatchResponse200 | CreateWatchResponse201 | Error | None:
    """ Create Watch

     >**Required Scope(s):** watch:create

    Starts watching a reference. We email every address on the watch as
    updates arrive. You get **one email per event**, never a batched digest,
    and never twice for the same event.

    ### One watch per reference

    Posting a reference you already watch **replaces** that watch's addresses
    rather than creating a second watch. It also re-enables the watch if you
    had removed it. The call is therefore safe to repeat. It answers `201`
    when it created a watch and `200` when it replaced one. To change a watch
    you already hold, `PATCH /watch/{watchId}` is the direct way.

    An account can have at most 250 active watches.

    ### Where the emails go

    `emails` is optional. Omit it and we use your account's default
    notification address, which is what an integration usually wants because
    an API client has no address of its own. If your account has no default
    notification address and you omit `emails`, we reject the request rather
    than create a watch that could never deliver anything.

    ### Which updates you get

    `eventTypes` is optional. Omit it, or send `null`, and you are told about
    everything. That is the default. Send a list to narrow it down.
    `GET /watch/event-types` returns the values you can use, with the labels
    that appear in the emails.

    Like `emails`, the list **replaces** what the watch had rather than adding
    to it. Re-posting without `eventTypes` puts a watch back to every event.

    ### What you may watch

    You can watch four kinds of thing, all through this one field. We work
    out which kind from the reference and tell you in `referenceType` on the
    response:

    * an **order**, by the carrier's reference or ours;
    * a technician **appointment**, by its carrier reference;
    * a **service**, by its carrier service id or a trunk's SIP username, or
      an interconnect by its `id` (`referenceType` is `service`), for
      `interconnect.down` and `interconnect.up`, or an IP transit service
      by its `id`, for `service.*` and its session and link events
      (`transit.sessionDown`, `transit.sessionUp`, `transit.linkDown`,
      `transit.linkUp`). A data service's watch also hears
      `service.offline` and `service.online` while your offline alerts are
      on;
    * an **outage**, by its register reference.

    The reference must belong to your account. Anything else answers `404`,
    including a reference that exists on another account. A `404` here never
    confirms whether something exists.

    An outage counts as yours when it affects services you hold. We decide
    that the same way `GET /outages` decides what to show you. You can watch
    exactly the outages you can already read, and no others.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateWatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateWatchResponse200 | CreateWatchResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
