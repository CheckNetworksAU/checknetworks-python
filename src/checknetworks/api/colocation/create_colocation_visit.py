from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_colocation_visit_body import CreateColocationVisitBody
from ...models.create_colocation_visit_response_201 import CreateColocationVisitResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: CreateColocationVisitBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/colocation/services/{id}/visits".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateColocationVisitResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateColocationVisitResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateColocationVisitResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateColocationVisitBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateColocationVisitResponse201 | Error]:
    """ Ask for a site visit to a colocation service

     >**Required Scope(s):** colocation:create

    Asks to visit your rack, as the portal's **Request a Visit** does. Name
    the visitors by their ids on the service's authorised people list, the
    day, and the window to arrive in, all on the site's Brisbane clock. The
    day must be today or later there.

    The visit is raised as a `site_visit` ticket, named in
    `ticketReference`. We approve or decline it there, which sends
    `colocation.visit.approved` or `colocation.visit.declined`. Visits are
    supervised, and each visitor needs photo ID that matches the list.

    A visitor not on the list, or removed from it, answers `422` on
    `visitorIds`. A past day answers `422` on `visitDate`, and a window that
    ends before it starts `422` on `arriveTo`. Another account's service
    answers `404`, and a decommissioned service `409`. A suspended account
    answers `403` `account_suspended`, as every write does.

    The `Idempotency-Key` header is required, so a retry never asks twice.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (CreateColocationVisitBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateColocationVisitResponse201 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateColocationVisitBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateColocationVisitResponse201 | Error | None:
    """ Ask for a site visit to a colocation service

     >**Required Scope(s):** colocation:create

    Asks to visit your rack, as the portal's **Request a Visit** does. Name
    the visitors by their ids on the service's authorised people list, the
    day, and the window to arrive in, all on the site's Brisbane clock. The
    day must be today or later there.

    The visit is raised as a `site_visit` ticket, named in
    `ticketReference`. We approve or decline it there, which sends
    `colocation.visit.approved` or `colocation.visit.declined`. Visits are
    supervised, and each visitor needs photo ID that matches the list.

    A visitor not on the list, or removed from it, answers `422` on
    `visitorIds`. A past day answers `422` on `visitDate`, and a window that
    ends before it starts `422` on `arriveTo`. Another account's service
    answers `404`, and a decommissioned service `409`. A suspended account
    answers `403` `account_suspended`, as every write does.

    The `Idempotency-Key` header is required, so a retry never asks twice.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (CreateColocationVisitBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateColocationVisitResponse201 | Error
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateColocationVisitBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateColocationVisitResponse201 | Error]:
    """ Ask for a site visit to a colocation service

     >**Required Scope(s):** colocation:create

    Asks to visit your rack, as the portal's **Request a Visit** does. Name
    the visitors by their ids on the service's authorised people list, the
    day, and the window to arrive in, all on the site's Brisbane clock. The
    day must be today or later there.

    The visit is raised as a `site_visit` ticket, named in
    `ticketReference`. We approve or decline it there, which sends
    `colocation.visit.approved` or `colocation.visit.declined`. Visits are
    supervised, and each visitor needs photo ID that matches the list.

    A visitor not on the list, or removed from it, answers `422` on
    `visitorIds`. A past day answers `422` on `visitDate`, and a window that
    ends before it starts `422` on `arriveTo`. Another account's service
    answers `404`, and a decommissioned service `409`. A suspended account
    answers `403` `account_suspended`, as every write does.

    The `Idempotency-Key` header is required, so a retry never asks twice.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (CreateColocationVisitBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateColocationVisitResponse201 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateColocationVisitBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateColocationVisitResponse201 | Error | None:
    """ Ask for a site visit to a colocation service

     >**Required Scope(s):** colocation:create

    Asks to visit your rack, as the portal's **Request a Visit** does. Name
    the visitors by their ids on the service's authorised people list, the
    day, and the window to arrive in, all on the site's Brisbane clock. The
    day must be today or later there.

    The visit is raised as a `site_visit` ticket, named in
    `ticketReference`. We approve or decline it there, which sends
    `colocation.visit.approved` or `colocation.visit.declined`. Visits are
    supervised, and each visitor needs photo ID that matches the list.

    A visitor not on the list, or removed from it, answers `422` on
    `visitorIds`. A past day answers `422` on `visitDate`, and a window that
    ends before it starts `422` on `arriveTo`. Another account's service
    answers `404`, and a decommissioned service `409`. A suspended account
    answers `403` `account_suspended`, as every write does.

    The `Idempotency-Key` header is required, so a retry never asks twice.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (CreateColocationVisitBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateColocationVisitResponse201 | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
