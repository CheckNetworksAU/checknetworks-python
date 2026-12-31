from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    plan_id: UUID,
    *,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    params["endUserRequested"] = end_user_requested

    params["forNonPayment"] = for_non_payment


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/fax/plans/{plan_id}".format(plan_id=quote(str(plan_id), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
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
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Close a Fax Plan

     >**Required Scope(s):** fax:delete

    Closes the plan. Every number comes off it and stops sending and receiving
    faxes: its sender addresses are removed and its Fax to Email route is
    cleared. The plan stops billing today. A fax already queued still sends.
    The plan keeps your `externalRef` and `metadata`.

    Closing a plan that is already closed changes nothing and returns `204`.

    Args:
        plan_id (UUID):
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        plan_id=plan_id,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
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
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Close a Fax Plan

     >**Required Scope(s):** fax:delete

    Closes the plan. Every number comes off it and stops sending and receiving
    faxes: its sender addresses are removed and its Fax to Email route is
    cleared. The plan stops billing today. A fax already queued still sends.
    The plan keeps your `externalRef` and `metadata`.

    Closing a plan that is already closed changes nothing and returns `204`.

    Args:
        plan_id (UUID):
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        plan_id=plan_id,
client=client,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    plan_id: UUID,
    *,
    client: AuthenticatedClient,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Close a Fax Plan

     >**Required Scope(s):** fax:delete

    Closes the plan. Every number comes off it and stops sending and receiving
    faxes: its sender addresses are removed and its Fax to Email route is
    cleared. The plan stops billing today. A fax already queued still sends.
    The plan keeps your `externalRef` and `metadata`.

    Closing a plan that is already closed changes nothing and returns `204`.

    Args:
        plan_id (UUID):
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        plan_id=plan_id,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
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
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Close a Fax Plan

     >**Required Scope(s):** fax:delete

    Closes the plan. Every number comes off it and stops sending and receiving
    faxes: its sender addresses are removed and its Fax to Email route is
    cleared. The plan stops billing today. A fax already queued still sends.
    The plan keeps your `externalRef` and `metadata`.

    Closing a plan that is already closed changes nothing and returns `204`.

    Args:
        plan_id (UUID):
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        plan_id=plan_id,
client=client,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
idempotency_key=idempotency_key,

    )).parsed
