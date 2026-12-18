from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.move_fax_plan_number_body import MoveFaxPlanNumberBody
from ...models.move_fax_plan_number_response_200 import MoveFaxPlanNumberResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    plan_id: UUID,
    number: str,
    *,
    body: MoveFaxPlanNumberBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/fax/plans/{plan_id}/numbers/{number}/move".format(plan_id=quote(str(plan_id), safe=""),number=quote(str(number), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MoveFaxPlanNumberResponse200 | None:
    if response.status_code == 200:
        response_200 = MoveFaxPlanNumberResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | MoveFaxPlanNumberResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    plan_id: UUID,
    number: str,
    *,
    client: AuthenticatedClient,
    body: MoveFaxPlanNumberBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | MoveFaxPlanNumberResponse200]:
    """ Move a Number to Another Fax Plan

     >**Required Scope(s):** fax:update

    Moves the number to another of your open fax plans in one step. Its sender
    addresses and Fax to Email route move with it, and each plan is charged
    for the days it held the number.

    The call answers `422` when the target plan cannot take the number. That
    is a Fax Bundle that already has its number, or an end user's plan when
    the number is not on that end user's services.

    Args:
        plan_id (UUID):
        number (str):
        idempotency_key (str | Unset):
        body (MoveFaxPlanNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MoveFaxPlanNumberResponse200]
     """


    kwargs = _get_kwargs(
        plan_id=plan_id,
number=number,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    plan_id: UUID,
    number: str,
    *,
    client: AuthenticatedClient,
    body: MoveFaxPlanNumberBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | MoveFaxPlanNumberResponse200 | None:
    """ Move a Number to Another Fax Plan

     >**Required Scope(s):** fax:update

    Moves the number to another of your open fax plans in one step. Its sender
    addresses and Fax to Email route move with it, and each plan is charged
    for the days it held the number.

    The call answers `422` when the target plan cannot take the number. That
    is a Fax Bundle that already has its number, or an end user's plan when
    the number is not on that end user's services.

    Args:
        plan_id (UUID):
        number (str):
        idempotency_key (str | Unset):
        body (MoveFaxPlanNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MoveFaxPlanNumberResponse200
     """


    return sync_detailed(
        plan_id=plan_id,
number=number,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    plan_id: UUID,
    number: str,
    *,
    client: AuthenticatedClient,
    body: MoveFaxPlanNumberBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | MoveFaxPlanNumberResponse200]:
    """ Move a Number to Another Fax Plan

     >**Required Scope(s):** fax:update

    Moves the number to another of your open fax plans in one step. Its sender
    addresses and Fax to Email route move with it, and each plan is charged
    for the days it held the number.

    The call answers `422` when the target plan cannot take the number. That
    is a Fax Bundle that already has its number, or an end user's plan when
    the number is not on that end user's services.

    Args:
        plan_id (UUID):
        number (str):
        idempotency_key (str | Unset):
        body (MoveFaxPlanNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MoveFaxPlanNumberResponse200]
     """


    kwargs = _get_kwargs(
        plan_id=plan_id,
number=number,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    plan_id: UUID,
    number: str,
    *,
    client: AuthenticatedClient,
    body: MoveFaxPlanNumberBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | MoveFaxPlanNumberResponse200 | None:
    """ Move a Number to Another Fax Plan

     >**Required Scope(s):** fax:update

    Moves the number to another of your open fax plans in one step. Its sender
    addresses and Fax to Email route move with it, and each plan is charged
    for the days it held the number.

    The call answers `422` when the target plan cannot take the number. That
    is a Fax Bundle that already has its number, or an end user's plan when
    the number is not on that end user's services.

    Args:
        plan_id (UUID):
        number (str):
        idempotency_key (str | Unset):
        body (MoveFaxPlanNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MoveFaxPlanNumberResponse200
     """


    return (await asyncio_detailed(
        plan_id=plan_id,
number=number,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
