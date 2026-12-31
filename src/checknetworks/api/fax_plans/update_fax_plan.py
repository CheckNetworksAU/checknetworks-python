from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_fax_plan_body import UpdateFaxPlanBody
from ...models.update_fax_plan_response_200 import UpdateFaxPlanResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    plan_id: UUID,
    *,
    body: UpdateFaxPlanBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/fax/plans/{plan_id}".format(plan_id=quote(str(plan_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateFaxPlanResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateFaxPlanResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateFaxPlanResponse200]:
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
    body: UpdateFaxPlanBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateFaxPlanResponse200]:
    """ Change a Fax Plan's Name or Reference

     >**Required Scope(s):** fax:update

    Sets your own `name`, `externalRef` and `metadata` on the plan, open or
    closed. Nothing else about the plan changes. A reference another of your
    fax plans holds is a 422, and then nothing changes. So is a request that
    sends none of the three fields. A field you leave out is left as it is.
    Send null to clear one. An empty `name` clears it too.

    A key for one end user cannot call this.

    Args:
        plan_id (UUID):
        idempotency_key (str | Unset):
        body (UpdateFaxPlanBody): Send `name`, `externalRef`, `metadata`, or any of them together.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateFaxPlanResponse200]
     """


    kwargs = _get_kwargs(
        plan_id=plan_id,
body=body,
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
    body: UpdateFaxPlanBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateFaxPlanResponse200 | None:
    """ Change a Fax Plan's Name or Reference

     >**Required Scope(s):** fax:update

    Sets your own `name`, `externalRef` and `metadata` on the plan, open or
    closed. Nothing else about the plan changes. A reference another of your
    fax plans holds is a 422, and then nothing changes. So is a request that
    sends none of the three fields. A field you leave out is left as it is.
    Send null to clear one. An empty `name` clears it too.

    A key for one end user cannot call this.

    Args:
        plan_id (UUID):
        idempotency_key (str | Unset):
        body (UpdateFaxPlanBody): Send `name`, `externalRef`, `metadata`, or any of them together.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateFaxPlanResponse200
     """


    return sync_detailed(
        plan_id=plan_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    plan_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateFaxPlanBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateFaxPlanResponse200]:
    """ Change a Fax Plan's Name or Reference

     >**Required Scope(s):** fax:update

    Sets your own `name`, `externalRef` and `metadata` on the plan, open or
    closed. Nothing else about the plan changes. A reference another of your
    fax plans holds is a 422, and then nothing changes. So is a request that
    sends none of the three fields. A field you leave out is left as it is.
    Send null to clear one. An empty `name` clears it too.

    A key for one end user cannot call this.

    Args:
        plan_id (UUID):
        idempotency_key (str | Unset):
        body (UpdateFaxPlanBody): Send `name`, `externalRef`, `metadata`, or any of them together.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateFaxPlanResponse200]
     """


    kwargs = _get_kwargs(
        plan_id=plan_id,
body=body,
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
    body: UpdateFaxPlanBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateFaxPlanResponse200 | None:
    """ Change a Fax Plan's Name or Reference

     >**Required Scope(s):** fax:update

    Sets your own `name`, `externalRef` and `metadata` on the plan, open or
    closed. Nothing else about the plan changes. A reference another of your
    fax plans holds is a 422, and then nothing changes. So is a request that
    sends none of the three fields. A field you leave out is left as it is.
    Send null to clear one. An empty `name` clears it too.

    A key for one end user cannot call this.

    Args:
        plan_id (UUID):
        idempotency_key (str | Unset):
        body (UpdateFaxPlanBody): Send `name`, `externalRef`, `metadata`, or any of them together.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateFaxPlanResponse200
     """


    return (await asyncio_detailed(
        plan_id=plan_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
