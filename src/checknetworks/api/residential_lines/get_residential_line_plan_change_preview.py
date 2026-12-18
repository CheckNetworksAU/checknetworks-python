from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_residential_line_plan_change_preview_plan import check_get_residential_line_plan_change_preview_plan
from ...models.get_residential_line_plan_change_preview_plan import GetResidentialLinePlanChangePreviewPlan
from ...models.get_residential_line_plan_change_preview_response_200 import GetResidentialLinePlanChangePreviewResponse200
from typing import cast



def _get_kwargs(
    username: str,
    *,
    plan: GetResidentialLinePlanChangePreviewPlan,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_plan: str = plan
    params["plan"] = json_plan


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/residential-lines/{username}/plan-change-preview".format(username=quote(str(username), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetResidentialLinePlanChangePreviewResponse200 | None:
    if response.status_code == 200:
        response_200 = GetResidentialLinePlanChangePreviewResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetResidentialLinePlanChangePreviewResponse200]:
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
    plan: GetResidentialLinePlanChangePreviewPlan,

) -> Response[Error | GetResidentialLinePlanChangePreviewResponse200]:
    """ Preview a Residential Line Plan Change

     >**Required Scope(s):** voice:read

    Prices what `PATCH /residential-lines/{username}` with the same `plan`
    would bill. A line's plan change takes effect at once: the new plan is
    charged pro rata for the rest of the month, and the old plan is credited
    its unused days. A change the PATCH would refuse, such as the plan the
    line is on, is `422`. Reading it changes nothing.

    Args:
        username (str):
        plan (GetResidentialLinePlanChangePreviewPlan):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetResidentialLinePlanChangePreviewResponse200]
     """


    kwargs = _get_kwargs(
        username=username,
plan=plan,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    username: str,
    *,
    client: AuthenticatedClient,
    plan: GetResidentialLinePlanChangePreviewPlan,

) -> Error | GetResidentialLinePlanChangePreviewResponse200 | None:
    """ Preview a Residential Line Plan Change

     >**Required Scope(s):** voice:read

    Prices what `PATCH /residential-lines/{username}` with the same `plan`
    would bill. A line's plan change takes effect at once: the new plan is
    charged pro rata for the rest of the month, and the old plan is credited
    its unused days. A change the PATCH would refuse, such as the plan the
    line is on, is `422`. Reading it changes nothing.

    Args:
        username (str):
        plan (GetResidentialLinePlanChangePreviewPlan):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetResidentialLinePlanChangePreviewResponse200
     """


    return sync_detailed(
        username=username,
client=client,
plan=plan,

    ).parsed

async def asyncio_detailed(
    username: str,
    *,
    client: AuthenticatedClient,
    plan: GetResidentialLinePlanChangePreviewPlan,

) -> Response[Error | GetResidentialLinePlanChangePreviewResponse200]:
    """ Preview a Residential Line Plan Change

     >**Required Scope(s):** voice:read

    Prices what `PATCH /residential-lines/{username}` with the same `plan`
    would bill. A line's plan change takes effect at once: the new plan is
    charged pro rata for the rest of the month, and the old plan is credited
    its unused days. A change the PATCH would refuse, such as the plan the
    line is on, is `422`. Reading it changes nothing.

    Args:
        username (str):
        plan (GetResidentialLinePlanChangePreviewPlan):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetResidentialLinePlanChangePreviewResponse200]
     """


    kwargs = _get_kwargs(
        username=username,
plan=plan,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    username: str,
    *,
    client: AuthenticatedClient,
    plan: GetResidentialLinePlanChangePreviewPlan,

) -> Error | GetResidentialLinePlanChangePreviewResponse200 | None:
    """ Preview a Residential Line Plan Change

     >**Required Scope(s):** voice:read

    Prices what `PATCH /residential-lines/{username}` with the same `plan`
    would bill. A line's plan change takes effect at once: the new plan is
    charged pro rata for the rest of the month, and the old plan is credited
    its unused days. A change the PATCH would refuse, such as the plan the
    line is on, is `422`. Reading it changes nothing.

    Args:
        username (str):
        plan (GetResidentialLinePlanChangePreviewPlan):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetResidentialLinePlanChangePreviewResponse200
     """


    return (await asyncio_detailed(
        username=username,
client=client,
plan=plan,

    )).parsed
