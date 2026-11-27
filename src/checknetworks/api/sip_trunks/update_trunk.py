from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_trunk_body import UpdateTrunkBody
from ...models.update_trunk_response_200 import UpdateTrunkResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    username: str,
    *,
    body: UpdateTrunkBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/trunks/{username}".format(username=quote(str(username), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateTrunkResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateTrunkResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateTrunkResponse200]:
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
    body: UpdateTrunkBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateTrunkResponse200]:
    """ Update SIP Trunk

     >**Required Scope(s):** voice:update

    Update settings on an existing SIP trunk. Fields not included in the request body will remain
    unchanged.

    ### Changing plan or channels

    `type` and `channels` are billing-affecting on an `ultimate` trunk — each
    channel is a recurring charge — so they follow the upgrade/downgrade rule
    rather than applying as a plain edit:

    * **Upgrades take effect immediately** and are billed from today. Moving
      `payg` → `ultimate` is an upgrade whatever the channel counts say, as is
      raising the channel count on an `ultimate` trunk.
    * **Downgrades take effect at the start of your next billing cycle.**
      Lowering the channel count, or moving `ultimate` → `payg`, is a
      downgrade. Channels in use above the new limit are never cut mid-period.

    When a plan change happens the response carries a `planChange` block. On a
    scheduled downgrade `result` still shows the plan the trunk is on **today**
    — `planChange.effectiveOn` is when the new one starts.

    Requesting a change supersedes any change already scheduled on the trunk,
    so an upgrade also clears a pending downgrade that would otherwise reverse
    it on the 1st. A scheduled change shows in the trunk's `pendingPlanChange`
    on every read until it applies, and `DELETE /trunks/{username}/plan-change`
    cancels it.

    Every field is checked before anything is applied, and the whole request
    applies in one step: a `422` (for example a caller ID you may not present)
    leaves recording, the plan and every other field as they were.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (UpdateTrunkBody | Unset): `cpsLimit` and `faxEnabled` are managed by Check Networks;
            a request that sends either is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateTrunkResponse200]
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
    body: UpdateTrunkBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateTrunkResponse200 | None:
    """ Update SIP Trunk

     >**Required Scope(s):** voice:update

    Update settings on an existing SIP trunk. Fields not included in the request body will remain
    unchanged.

    ### Changing plan or channels

    `type` and `channels` are billing-affecting on an `ultimate` trunk — each
    channel is a recurring charge — so they follow the upgrade/downgrade rule
    rather than applying as a plain edit:

    * **Upgrades take effect immediately** and are billed from today. Moving
      `payg` → `ultimate` is an upgrade whatever the channel counts say, as is
      raising the channel count on an `ultimate` trunk.
    * **Downgrades take effect at the start of your next billing cycle.**
      Lowering the channel count, or moving `ultimate` → `payg`, is a
      downgrade. Channels in use above the new limit are never cut mid-period.

    When a plan change happens the response carries a `planChange` block. On a
    scheduled downgrade `result` still shows the plan the trunk is on **today**
    — `planChange.effectiveOn` is when the new one starts.

    Requesting a change supersedes any change already scheduled on the trunk,
    so an upgrade also clears a pending downgrade that would otherwise reverse
    it on the 1st. A scheduled change shows in the trunk's `pendingPlanChange`
    on every read until it applies, and `DELETE /trunks/{username}/plan-change`
    cancels it.

    Every field is checked before anything is applied, and the whole request
    applies in one step: a `422` (for example a caller ID you may not present)
    leaves recording, the plan and every other field as they were.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (UpdateTrunkBody | Unset): `cpsLimit` and `faxEnabled` are managed by Check Networks;
            a request that sends either is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateTrunkResponse200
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
    body: UpdateTrunkBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateTrunkResponse200]:
    """ Update SIP Trunk

     >**Required Scope(s):** voice:update

    Update settings on an existing SIP trunk. Fields not included in the request body will remain
    unchanged.

    ### Changing plan or channels

    `type` and `channels` are billing-affecting on an `ultimate` trunk — each
    channel is a recurring charge — so they follow the upgrade/downgrade rule
    rather than applying as a plain edit:

    * **Upgrades take effect immediately** and are billed from today. Moving
      `payg` → `ultimate` is an upgrade whatever the channel counts say, as is
      raising the channel count on an `ultimate` trunk.
    * **Downgrades take effect at the start of your next billing cycle.**
      Lowering the channel count, or moving `ultimate` → `payg`, is a
      downgrade. Channels in use above the new limit are never cut mid-period.

    When a plan change happens the response carries a `planChange` block. On a
    scheduled downgrade `result` still shows the plan the trunk is on **today**
    — `planChange.effectiveOn` is when the new one starts.

    Requesting a change supersedes any change already scheduled on the trunk,
    so an upgrade also clears a pending downgrade that would otherwise reverse
    it on the 1st. A scheduled change shows in the trunk's `pendingPlanChange`
    on every read until it applies, and `DELETE /trunks/{username}/plan-change`
    cancels it.

    Every field is checked before anything is applied, and the whole request
    applies in one step: a `422` (for example a caller ID you may not present)
    leaves recording, the plan and every other field as they were.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (UpdateTrunkBody | Unset): `cpsLimit` and `faxEnabled` are managed by Check Networks;
            a request that sends either is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateTrunkResponse200]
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
    body: UpdateTrunkBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateTrunkResponse200 | None:
    """ Update SIP Trunk

     >**Required Scope(s):** voice:update

    Update settings on an existing SIP trunk. Fields not included in the request body will remain
    unchanged.

    ### Changing plan or channels

    `type` and `channels` are billing-affecting on an `ultimate` trunk — each
    channel is a recurring charge — so they follow the upgrade/downgrade rule
    rather than applying as a plain edit:

    * **Upgrades take effect immediately** and are billed from today. Moving
      `payg` → `ultimate` is an upgrade whatever the channel counts say, as is
      raising the channel count on an `ultimate` trunk.
    * **Downgrades take effect at the start of your next billing cycle.**
      Lowering the channel count, or moving `ultimate` → `payg`, is a
      downgrade. Channels in use above the new limit are never cut mid-period.

    When a plan change happens the response carries a `planChange` block. On a
    scheduled downgrade `result` still shows the plan the trunk is on **today**
    — `planChange.effectiveOn` is when the new one starts.

    Requesting a change supersedes any change already scheduled on the trunk,
    so an upgrade also clears a pending downgrade that would otherwise reverse
    it on the 1st. A scheduled change shows in the trunk's `pendingPlanChange`
    on every read until it applies, and `DELETE /trunks/{username}/plan-change`
    cancels it.

    Every field is checked before anything is applied, and the whole request
    applies in one step: a `422` (for example a caller ID you may not present)
    leaves recording, the plan and every other field as they were.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (UpdateTrunkBody | Unset): `cpsLimit` and `faxEnabled` are managed by Check Networks;
            a request that sends either is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateTrunkResponse200
     """


    return (await asyncio_detailed(
        username=username,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
