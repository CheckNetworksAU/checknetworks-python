from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_trunk_plan_change_preview_response_200 import GetTrunkPlanChangePreviewResponse200
from ...models.get_trunk_plan_change_preview_type import check_get_trunk_plan_change_preview_type
from ...models.get_trunk_plan_change_preview_type import GetTrunkPlanChangePreviewType
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    username: str,
    *,
    type_: GetTrunkPlanChangePreviewType,
    channels: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_type_: str = type_
    params["type"] = json_type_

    params["channels"] = channels


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/trunks/{username}/plan-change-preview".format(username=quote(str(username), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetTrunkPlanChangePreviewResponse200 | None:
    if response.status_code == 200:
        response_200 = GetTrunkPlanChangePreviewResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetTrunkPlanChangePreviewResponse200]:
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
    type_: GetTrunkPlanChangePreviewType,
    channels: int | Unset = UNSET,

) -> Response[Error | GetTrunkPlanChangePreviewResponse200]:
    """ Preview a Trunk Plan Change

     >**Required Scope(s):** voice:read

    Prices what `PATCH /trunks/{username}` with the same `type` and
    `channels` would bill, and says when it takes effect. An upgrade takes
    effect at once and is charged pro rata for the rest of the month. A
    downgrade takes effect on the 1st. A change the PATCH would refuse, such
    as the plan the trunk is on, is `422`. Reading it changes nothing.

    Args:
        username (str):
        type_ (GetTrunkPlanChangePreviewType):
        channels (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTrunkPlanChangePreviewResponse200]
     """


    kwargs = _get_kwargs(
        username=username,
type_=type_,
channels=channels,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    username: str,
    *,
    client: AuthenticatedClient,
    type_: GetTrunkPlanChangePreviewType,
    channels: int | Unset = UNSET,

) -> Error | GetTrunkPlanChangePreviewResponse200 | None:
    """ Preview a Trunk Plan Change

     >**Required Scope(s):** voice:read

    Prices what `PATCH /trunks/{username}` with the same `type` and
    `channels` would bill, and says when it takes effect. An upgrade takes
    effect at once and is charged pro rata for the rest of the month. A
    downgrade takes effect on the 1st. A change the PATCH would refuse, such
    as the plan the trunk is on, is `422`. Reading it changes nothing.

    Args:
        username (str):
        type_ (GetTrunkPlanChangePreviewType):
        channels (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTrunkPlanChangePreviewResponse200
     """


    return sync_detailed(
        username=username,
client=client,
type_=type_,
channels=channels,

    ).parsed

async def asyncio_detailed(
    username: str,
    *,
    client: AuthenticatedClient,
    type_: GetTrunkPlanChangePreviewType,
    channels: int | Unset = UNSET,

) -> Response[Error | GetTrunkPlanChangePreviewResponse200]:
    """ Preview a Trunk Plan Change

     >**Required Scope(s):** voice:read

    Prices what `PATCH /trunks/{username}` with the same `type` and
    `channels` would bill, and says when it takes effect. An upgrade takes
    effect at once and is charged pro rata for the rest of the month. A
    downgrade takes effect on the 1st. A change the PATCH would refuse, such
    as the plan the trunk is on, is `422`. Reading it changes nothing.

    Args:
        username (str):
        type_ (GetTrunkPlanChangePreviewType):
        channels (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTrunkPlanChangePreviewResponse200]
     """


    kwargs = _get_kwargs(
        username=username,
type_=type_,
channels=channels,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    username: str,
    *,
    client: AuthenticatedClient,
    type_: GetTrunkPlanChangePreviewType,
    channels: int | Unset = UNSET,

) -> Error | GetTrunkPlanChangePreviewResponse200 | None:
    """ Preview a Trunk Plan Change

     >**Required Scope(s):** voice:read

    Prices what `PATCH /trunks/{username}` with the same `type` and
    `channels` would bill, and says when it takes effect. An upgrade takes
    effect at once and is charged pro rata for the rest of the month. A
    downgrade takes effect on the 1st. A change the PATCH would refuse, such
    as the plan the trunk is on, is `422`. Reading it changes nothing.

    Args:
        username (str):
        type_ (GetTrunkPlanChangePreviewType):
        channels (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTrunkPlanChangePreviewResponse200
     """


    return (await asyncio_detailed(
        username=username,
client=client,
type_=type_,
channels=channels,

    )).parsed
