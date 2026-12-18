from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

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



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateTrunkResponse200 | None:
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateTrunkResponse200]:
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

    Updates settings on an existing SIP trunk. Fields you leave out stay unchanged.

    ### Changing plan or channels

    On an `ultimate` trunk, `type` and `channels` affect billing, because each
    channel is a recurring charge. So they follow the upgrade and downgrade
    rule rather than applying as a plain edit.

    * **Upgrades take effect immediately** and are billed from today. Moving
      `payg` to `ultimate` is an upgrade whatever the channel counts say. So is
      raising the channel count on an `ultimate` trunk.
    * **Downgrades take effect at the start of your next billing cycle.**
      Lowering the channel count, or moving `ultimate` to `payg`, is a
      downgrade. We never cut channels in use above the new limit mid-period.

    When a plan change happens, the response carries a `planChange` block. On
    a scheduled downgrade, `result` still shows the plan the trunk is on
    **today**. `planChange.effectiveOn` is when the new one starts.

    Requesting a change supersedes any change already scheduled on the trunk.
    So an upgrade also clears a pending downgrade that would otherwise reverse
    it on the 1st. A scheduled change shows in the trunk's `pendingPlanChange`
    on every read until it applies. `DELETE /trunks/{username}/plan-change`
    cancels it.

    We check every field before we apply anything, and the whole request
    applies in one step. A `422` leaves recording, the plan and every other
    field as they were. A caller ID you may not present is one example.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (UpdateTrunkBody | Unset): Check Networks manages `cpsLimit` and `faxEnabled`. A
            request that sends either is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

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

    Updates settings on an existing SIP trunk. Fields you leave out stay unchanged.

    ### Changing plan or channels

    On an `ultimate` trunk, `type` and `channels` affect billing, because each
    channel is a recurring charge. So they follow the upgrade and downgrade
    rule rather than applying as a plain edit.

    * **Upgrades take effect immediately** and are billed from today. Moving
      `payg` to `ultimate` is an upgrade whatever the channel counts say. So is
      raising the channel count on an `ultimate` trunk.
    * **Downgrades take effect at the start of your next billing cycle.**
      Lowering the channel count, or moving `ultimate` to `payg`, is a
      downgrade. We never cut channels in use above the new limit mid-period.

    When a plan change happens, the response carries a `planChange` block. On
    a scheduled downgrade, `result` still shows the plan the trunk is on
    **today**. `planChange.effectiveOn` is when the new one starts.

    Requesting a change supersedes any change already scheduled on the trunk.
    So an upgrade also clears a pending downgrade that would otherwise reverse
    it on the 1st. A scheduled change shows in the trunk's `pendingPlanChange`
    on every read until it applies. `DELETE /trunks/{username}/plan-change`
    cancels it.

    We check every field before we apply anything, and the whole request
    applies in one step. A `422` leaves recording, the plan and every other
    field as they were. A caller ID you may not present is one example.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (UpdateTrunkBody | Unset): Check Networks manages `cpsLimit` and `faxEnabled`. A
            request that sends either is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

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

    Updates settings on an existing SIP trunk. Fields you leave out stay unchanged.

    ### Changing plan or channels

    On an `ultimate` trunk, `type` and `channels` affect billing, because each
    channel is a recurring charge. So they follow the upgrade and downgrade
    rule rather than applying as a plain edit.

    * **Upgrades take effect immediately** and are billed from today. Moving
      `payg` to `ultimate` is an upgrade whatever the channel counts say. So is
      raising the channel count on an `ultimate` trunk.
    * **Downgrades take effect at the start of your next billing cycle.**
      Lowering the channel count, or moving `ultimate` to `payg`, is a
      downgrade. We never cut channels in use above the new limit mid-period.

    When a plan change happens, the response carries a `planChange` block. On
    a scheduled downgrade, `result` still shows the plan the trunk is on
    **today**. `planChange.effectiveOn` is when the new one starts.

    Requesting a change supersedes any change already scheduled on the trunk.
    So an upgrade also clears a pending downgrade that would otherwise reverse
    it on the 1st. A scheduled change shows in the trunk's `pendingPlanChange`
    on every read until it applies. `DELETE /trunks/{username}/plan-change`
    cancels it.

    We check every field before we apply anything, and the whole request
    applies in one step. A `422` leaves recording, the plan and every other
    field as they were. A caller ID you may not present is one example.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (UpdateTrunkBody | Unset): Check Networks manages `cpsLimit` and `faxEnabled`. A
            request that sends either is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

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

    Updates settings on an existing SIP trunk. Fields you leave out stay unchanged.

    ### Changing plan or channels

    On an `ultimate` trunk, `type` and `channels` affect billing, because each
    channel is a recurring charge. So they follow the upgrade and downgrade
    rule rather than applying as a plain edit.

    * **Upgrades take effect immediately** and are billed from today. Moving
      `payg` to `ultimate` is an upgrade whatever the channel counts say. So is
      raising the channel count on an `ultimate` trunk.
    * **Downgrades take effect at the start of your next billing cycle.**
      Lowering the channel count, or moving `ultimate` to `payg`, is a
      downgrade. We never cut channels in use above the new limit mid-period.

    When a plan change happens, the response carries a `planChange` block. On
    a scheduled downgrade, `result` still shows the plan the trunk is on
    **today**. `planChange.effectiveOn` is when the new one starts.

    Requesting a change supersedes any change already scheduled on the trunk.
    So an upgrade also clears a pending downgrade that would otherwise reverse
    it on the 1st. A scheduled change shows in the trunk's `pendingPlanChange`
    on every read until it applies. `DELETE /trunks/{username}/plan-change`
    cancels it.

    We check every field before we apply anything, and the whole request
    applies in one step. A `422` leaves recording, the plan and every other
    field as they were. A caller ID you may not present is one example.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (UpdateTrunkBody | Unset): Check Networks manages `cpsLimit` and `faxEnabled`. A
            request that sends either is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateTrunkResponse200
     """


    return (await asyncio_detailed(
        username=username,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
