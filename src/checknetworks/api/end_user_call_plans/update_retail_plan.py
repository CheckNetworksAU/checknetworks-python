from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_retail_plan_body import UpdateRetailPlanBody
from ...models.update_retail_plan_response_200 import UpdateRetailPlanResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    plan_id: UUID,
    *,
    body: UpdateRetailPlanBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    json_brand: str | Unset = UNSET
    if not isinstance(brand, Unset):
        json_brand = str(brand)
    params["brand"] = json_brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/retail/plans/{plan_id}".format(plan_id=quote(str(plan_id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateRetailPlanResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateRetailPlanResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateRetailPlanResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    plan_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateRetailPlanBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateRetailPlanResponse200]:
    """ Change a Call Plan's Details

     >**Required Scope(s):** retail:update

    Changes the plan's name, code, description or currency. Send only the
    fields to change. These belong to the plan, not a version. So the change
    is live at once and opens no draft.

    Args:
        plan_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (UpdateRetailPlanBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateRetailPlanResponse200]
     """


    kwargs = _get_kwargs(
        plan_id=plan_id,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    plan_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateRetailPlanBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateRetailPlanResponse200 | None:
    """ Change a Call Plan's Details

     >**Required Scope(s):** retail:update

    Changes the plan's name, code, description or currency. Send only the
    fields to change. These belong to the plan, not a version. So the change
    is live at once and opens no draft.

    Args:
        plan_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (UpdateRetailPlanBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateRetailPlanResponse200
     """


    return sync_detailed(
        plan_id=plan_id,
client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    plan_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateRetailPlanBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateRetailPlanResponse200]:
    """ Change a Call Plan's Details

     >**Required Scope(s):** retail:update

    Changes the plan's name, code, description or currency. Send only the
    fields to change. These belong to the plan, not a version. So the change
    is live at once and opens no draft.

    Args:
        plan_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (UpdateRetailPlanBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateRetailPlanResponse200]
     """


    kwargs = _get_kwargs(
        plan_id=plan_id,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    plan_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateRetailPlanBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateRetailPlanResponse200 | None:
    """ Change a Call Plan's Details

     >**Required Scope(s):** retail:update

    Changes the plan's name, code, description or currency. Send only the
    fields to change. These belong to the plan, not a version. So the change
    is live at once and opens no draft.

    Args:
        plan_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (UpdateRetailPlanBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateRetailPlanResponse200
     """


    return (await asyncio_detailed(
        plan_id=plan_id,
client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
