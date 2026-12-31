from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_end_user_service_change_options_response_200 import GetEndUserServiceChangeOptionsResponse200
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    assignment_id: UUID,
    *,
    portal_user: str,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["portalUser"] = portal_user


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/end-users/{end_user}/services/{assignment_id}/change-options".format(end_user=quote(str(end_user), safe=""),assignment_id=quote(str(assignment_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetEndUserServiceChangeOptionsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetEndUserServiceChangeOptionsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetEndUserServiceChangeOptionsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    assignment_id: UUID,
    *,
    client: AuthenticatedClient,
    portal_user: str,

) -> Response[Error | GetEndUserServiceChangeOptionsResponse200]:
    """ List the Changes an End User Can Ask For

     >**Required Scope(s):** end-users:update

    Lists the changes one login is offered on one of the end user's services,
    as Request a Change does in the end-user portal. You choose them under
    End-User Changes in your Retail Settings. A change you have hidden is left
    out. The list is empty for a login without both the Services and Make
    Changes permissions.

    `mode` is `request` when the change reaches you as a ticket, or
    `immediate` when it is set to Acts at Once. `plans` lists the plans to
    choose from when a plan change is placed at once. When it is null, a plan
    change reaches you as a ticket, and `plan` is what the end user wants in
    their own words.

    The TCP Code asks that they see what a new plan has that theirs lacks
    before they change. For a plan change, show them the plan's `features`,
    and everything in `show`, before you send it: we keep both with the
    change as what they were shown.

    Args:
        end_user (str):
        assignment_id (UUID):
        portal_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEndUserServiceChangeOptionsResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
assignment_id=assignment_id,
portal_user=portal_user,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    assignment_id: UUID,
    *,
    client: AuthenticatedClient,
    portal_user: str,

) -> Error | GetEndUserServiceChangeOptionsResponse200 | None:
    """ List the Changes an End User Can Ask For

     >**Required Scope(s):** end-users:update

    Lists the changes one login is offered on one of the end user's services,
    as Request a Change does in the end-user portal. You choose them under
    End-User Changes in your Retail Settings. A change you have hidden is left
    out. The list is empty for a login without both the Services and Make
    Changes permissions.

    `mode` is `request` when the change reaches you as a ticket, or
    `immediate` when it is set to Acts at Once. `plans` lists the plans to
    choose from when a plan change is placed at once. When it is null, a plan
    change reaches you as a ticket, and `plan` is what the end user wants in
    their own words.

    The TCP Code asks that they see what a new plan has that theirs lacks
    before they change. For a plan change, show them the plan's `features`,
    and everything in `show`, before you send it: we keep both with the
    change as what they were shown.

    Args:
        end_user (str):
        assignment_id (UUID):
        portal_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEndUserServiceChangeOptionsResponse200
     """


    return sync_detailed(
        end_user=end_user,
assignment_id=assignment_id,
client=client,
portal_user=portal_user,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    assignment_id: UUID,
    *,
    client: AuthenticatedClient,
    portal_user: str,

) -> Response[Error | GetEndUserServiceChangeOptionsResponse200]:
    """ List the Changes an End User Can Ask For

     >**Required Scope(s):** end-users:update

    Lists the changes one login is offered on one of the end user's services,
    as Request a Change does in the end-user portal. You choose them under
    End-User Changes in your Retail Settings. A change you have hidden is left
    out. The list is empty for a login without both the Services and Make
    Changes permissions.

    `mode` is `request` when the change reaches you as a ticket, or
    `immediate` when it is set to Acts at Once. `plans` lists the plans to
    choose from when a plan change is placed at once. When it is null, a plan
    change reaches you as a ticket, and `plan` is what the end user wants in
    their own words.

    The TCP Code asks that they see what a new plan has that theirs lacks
    before they change. For a plan change, show them the plan's `features`,
    and everything in `show`, before you send it: we keep both with the
    change as what they were shown.

    Args:
        end_user (str):
        assignment_id (UUID):
        portal_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEndUserServiceChangeOptionsResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
assignment_id=assignment_id,
portal_user=portal_user,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    assignment_id: UUID,
    *,
    client: AuthenticatedClient,
    portal_user: str,

) -> Error | GetEndUserServiceChangeOptionsResponse200 | None:
    """ List the Changes an End User Can Ask For

     >**Required Scope(s):** end-users:update

    Lists the changes one login is offered on one of the end user's services,
    as Request a Change does in the end-user portal. You choose them under
    End-User Changes in your Retail Settings. A change you have hidden is left
    out. The list is empty for a login without both the Services and Make
    Changes permissions.

    `mode` is `request` when the change reaches you as a ticket, or
    `immediate` when it is set to Acts at Once. `plans` lists the plans to
    choose from when a plan change is placed at once. When it is null, a plan
    change reaches you as a ticket, and `plan` is what the end user wants in
    their own words.

    The TCP Code asks that they see what a new plan has that theirs lacks
    before they change. For a plan change, show them the plan's `features`,
    and everything in `show`, before you send it: we keep both with the
    change as what they were shown.

    Args:
        end_user (str):
        assignment_id (UUID):
        portal_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEndUserServiceChangeOptionsResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
assignment_id=assignment_id,
client=client,
portal_user=portal_user,

    )).parsed
