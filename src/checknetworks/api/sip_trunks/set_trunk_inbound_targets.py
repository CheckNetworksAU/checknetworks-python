from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_trunk_inbound_targets_body import SetTrunkInboundTargetsBody
from ...models.set_trunk_inbound_targets_response_200 import SetTrunkInboundTargetsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    username: str,
    *,
    body: SetTrunkInboundTargetsBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/trunks/{username}/inbound-targets".format(username=quote(str(username), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SetTrunkInboundTargetsResponse200 | None:
    if response.status_code == 200:
        response_200 = SetTrunkInboundTargetsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SetTrunkInboundTargetsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    username: str,
    *,
    client: AuthenticatedClient,
    body: SetTrunkInboundTargetsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetTrunkInboundTargetsResponse200]:
    """ Set Trunk Inbound Targets

     >**Required Scope(s):** voice:update

    Replaces the list of places the trunk's inbound calls go when it does not
    register. Use it for a PBX or SBC that authenticates by IP address and
    never registers. Send the whole list every time, in the order to try
    them. Up to 4 targets. An empty list removes them all.

    A call to one of the trunk's numbers goes to the first target. We move
    to the next when a target sends nothing back within 5 seconds or answers
    with a 5xx. A target that answers busy, not found or declined has
    answered, and the number's own failover runs from there. When the trunk
    is registered, calls go to the registration and the targets are not used.

    The change reaches the SBC on its next policy reload. We record it in the
    trunk's history, with the list before it. A refused target answers 422
    naming the target's place in the list, for example `targets.1`. Nothing
    is changed. A Residential Line has no inbound targets.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (SetTrunkInboundTargetsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetTrunkInboundTargetsResponse200]
     """


    kwargs = _get_kwargs(
        username=username,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    username: str,
    *,
    client: AuthenticatedClient,
    body: SetTrunkInboundTargetsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetTrunkInboundTargetsResponse200 | None:
    """ Set Trunk Inbound Targets

     >**Required Scope(s):** voice:update

    Replaces the list of places the trunk's inbound calls go when it does not
    register. Use it for a PBX or SBC that authenticates by IP address and
    never registers. Send the whole list every time, in the order to try
    them. Up to 4 targets. An empty list removes them all.

    A call to one of the trunk's numbers goes to the first target. We move
    to the next when a target sends nothing back within 5 seconds or answers
    with a 5xx. A target that answers busy, not found or declined has
    answered, and the number's own failover runs from there. When the trunk
    is registered, calls go to the registration and the targets are not used.

    The change reaches the SBC on its next policy reload. We record it in the
    trunk's history, with the list before it. A refused target answers 422
    naming the target's place in the list, for example `targets.1`. Nothing
    is changed. A Residential Line has no inbound targets.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (SetTrunkInboundTargetsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetTrunkInboundTargetsResponse200
     """


    return sync_detailed(
        username=username,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    username: str,
    *,
    client: AuthenticatedClient,
    body: SetTrunkInboundTargetsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetTrunkInboundTargetsResponse200]:
    """ Set Trunk Inbound Targets

     >**Required Scope(s):** voice:update

    Replaces the list of places the trunk's inbound calls go when it does not
    register. Use it for a PBX or SBC that authenticates by IP address and
    never registers. Send the whole list every time, in the order to try
    them. Up to 4 targets. An empty list removes them all.

    A call to one of the trunk's numbers goes to the first target. We move
    to the next when a target sends nothing back within 5 seconds or answers
    with a 5xx. A target that answers busy, not found or declined has
    answered, and the number's own failover runs from there. When the trunk
    is registered, calls go to the registration and the targets are not used.

    The change reaches the SBC on its next policy reload. We record it in the
    trunk's history, with the list before it. A refused target answers 422
    naming the target's place in the list, for example `targets.1`. Nothing
    is changed. A Residential Line has no inbound targets.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (SetTrunkInboundTargetsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetTrunkInboundTargetsResponse200]
     """


    kwargs = _get_kwargs(
        username=username,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    username: str,
    *,
    client: AuthenticatedClient,
    body: SetTrunkInboundTargetsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetTrunkInboundTargetsResponse200 | None:
    """ Set Trunk Inbound Targets

     >**Required Scope(s):** voice:update

    Replaces the list of places the trunk's inbound calls go when it does not
    register. Use it for a PBX or SBC that authenticates by IP address and
    never registers. Send the whole list every time, in the order to try
    them. Up to 4 targets. An empty list removes them all.

    A call to one of the trunk's numbers goes to the first target. We move
    to the next when a target sends nothing back within 5 seconds or answers
    with a 5xx. A target that answers busy, not found or declined has
    answered, and the number's own failover runs from there. When the trunk
    is registered, calls go to the registration and the targets are not used.

    The change reaches the SBC on its next policy reload. We record it in the
    trunk's history, with the list before it. A refused target answers 422
    naming the target's place in the list, for example `targets.1`. Nothing
    is changed. A Residential Line has no inbound targets.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (SetTrunkInboundTargetsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetTrunkInboundTargetsResponse200
     """


    return (await asyncio_detailed(
        username=username,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
