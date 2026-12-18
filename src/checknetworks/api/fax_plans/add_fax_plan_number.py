from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_fax_plan_number_body import AddFaxPlanNumberBody
from ...models.add_fax_plan_number_response_201 import AddFaxPlanNumberResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    plan_id: UUID,
    *,
    body: AddFaxPlanNumberBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/fax/plans/{plan_id}/numbers".format(plan_id=quote(str(plan_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AddFaxPlanNumberResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = AddFaxPlanNumberResponse201.from_dict(response.json())



        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AddFaxPlanNumberResponse201 | Error]:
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
    body: AddFaxPlanNumberBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddFaxPlanNumberResponse201 | Error]:
    """ Add a Number to a Fax Plan

     >**Required Scope(s):** fax:create

    Puts one of your active numbers on the plan. From then on it can send and
    receive faxes, and it has no separate monthly number charge.

    The call answers `422` in these cases:

    - The number is already on a fax plan. Move it instead.
    - The plan is a Fax Bundle that already has its one number.
    - The plan is for an end user and the number is not on that end user's
      services.
    - The plan is closed.

    Args:
        plan_id (UUID):
        idempotency_key (str | Unset):
        body (AddFaxPlanNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddFaxPlanNumberResponse201 | Error]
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
    body: AddFaxPlanNumberBody,
    idempotency_key: str | Unset = UNSET,

) -> AddFaxPlanNumberResponse201 | Error | None:
    """ Add a Number to a Fax Plan

     >**Required Scope(s):** fax:create

    Puts one of your active numbers on the plan. From then on it can send and
    receive faxes, and it has no separate monthly number charge.

    The call answers `422` in these cases:

    - The number is already on a fax plan. Move it instead.
    - The plan is a Fax Bundle that already has its one number.
    - The plan is for an end user and the number is not on that end user's
      services.
    - The plan is closed.

    Args:
        plan_id (UUID):
        idempotency_key (str | Unset):
        body (AddFaxPlanNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddFaxPlanNumberResponse201 | Error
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
    body: AddFaxPlanNumberBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddFaxPlanNumberResponse201 | Error]:
    """ Add a Number to a Fax Plan

     >**Required Scope(s):** fax:create

    Puts one of your active numbers on the plan. From then on it can send and
    receive faxes, and it has no separate monthly number charge.

    The call answers `422` in these cases:

    - The number is already on a fax plan. Move it instead.
    - The plan is a Fax Bundle that already has its one number.
    - The plan is for an end user and the number is not on that end user's
      services.
    - The plan is closed.

    Args:
        plan_id (UUID):
        idempotency_key (str | Unset):
        body (AddFaxPlanNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddFaxPlanNumberResponse201 | Error]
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
    body: AddFaxPlanNumberBody,
    idempotency_key: str | Unset = UNSET,

) -> AddFaxPlanNumberResponse201 | Error | None:
    """ Add a Number to a Fax Plan

     >**Required Scope(s):** fax:create

    Puts one of your active numbers on the plan. From then on it can send and
    receive faxes, and it has no separate monthly number charge.

    The call answers `422` in these cases:

    - The number is already on a fax plan. Move it instead.
    - The plan is a Fax Bundle that already has its one number.
    - The plan is for an end user and the number is not on that end user's
      services.
    - The plan is closed.

    Args:
        plan_id (UUID):
        idempotency_key (str | Unset):
        body (AddFaxPlanNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddFaxPlanNumberResponse201 | Error
     """


    return (await asyncio_detailed(
        plan_id=plan_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
