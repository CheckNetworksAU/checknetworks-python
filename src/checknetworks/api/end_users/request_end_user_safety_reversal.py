from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.request_end_user_safety_reversal_response_200 import RequestEndUserSafetyReversalResponse200
from ...models.request_end_user_safety_reversal_response_201 import RequestEndUserSafetyReversalResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/safety-reversals".format(end_user=quote(str(end_user), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RequestEndUserSafetyReversalResponse200 | RequestEndUserSafetyReversalResponse201 | None:
    if response.status_code == 200:
        response_200 = RequestEndUserSafetyReversalResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 201:
        response_201 = RequestEndUserSafetyReversalResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | RequestEndUserSafetyReversalResponse200 | RequestEndUserSafetyReversalResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RequestEndUserSafetyReversalResponse200 | RequestEndUserSafetyReversalResponse201]:
    """ Ask Us Urgently to Restore Services

     >**Required Scope(s):** safety:update

    **Legal obligations attach to this endpoint.** Read the End users safety
    help page before you use it.

    For an end user whose service is restricted, suspended or disconnected
    and who is at risk because of domestic, family or sexual violence. We are
    alerted at once and restore their services as a matter of urgency, even
    while your own account is suspended. This is the one change a suspended
    account can still make.

    There is no body. Don't send us who they are or why. We open an Urgent
    ticket that gives only their number.

    Asking again while a request is open returns that request, with 200. The
    call answers 409 when only your own suspension holds them: call
    `POST /end-users/{endUser}/reactivate`, which is faster.

    Args:
        end_user (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RequestEndUserSafetyReversalResponse200 | RequestEndUserSafetyReversalResponse201]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | RequestEndUserSafetyReversalResponse200 | RequestEndUserSafetyReversalResponse201 | None:
    """ Ask Us Urgently to Restore Services

     >**Required Scope(s):** safety:update

    **Legal obligations attach to this endpoint.** Read the End users safety
    help page before you use it.

    For an end user whose service is restricted, suspended or disconnected
    and who is at risk because of domestic, family or sexual violence. We are
    alerted at once and restore their services as a matter of urgency, even
    while your own account is suspended. This is the one change a suspended
    account can still make.

    There is no body. Don't send us who they are or why. We open an Urgent
    ticket that gives only their number.

    Asking again while a request is open returns that request, with 200. The
    call answers 409 when only your own suspension holds them: call
    `POST /end-users/{endUser}/reactivate`, which is faster.

    Args:
        end_user (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RequestEndUserSafetyReversalResponse200 | RequestEndUserSafetyReversalResponse201
     """


    return sync_detailed(
        end_user=end_user,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RequestEndUserSafetyReversalResponse200 | RequestEndUserSafetyReversalResponse201]:
    """ Ask Us Urgently to Restore Services

     >**Required Scope(s):** safety:update

    **Legal obligations attach to this endpoint.** Read the End users safety
    help page before you use it.

    For an end user whose service is restricted, suspended or disconnected
    and who is at risk because of domestic, family or sexual violence. We are
    alerted at once and restore their services as a matter of urgency, even
    while your own account is suspended. This is the one change a suspended
    account can still make.

    There is no body. Don't send us who they are or why. We open an Urgent
    ticket that gives only their number.

    Asking again while a request is open returns that request, with 200. The
    call answers 409 when only your own suspension holds them: call
    `POST /end-users/{endUser}/reactivate`, which is faster.

    Args:
        end_user (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RequestEndUserSafetyReversalResponse200 | RequestEndUserSafetyReversalResponse201]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | RequestEndUserSafetyReversalResponse200 | RequestEndUserSafetyReversalResponse201 | None:
    """ Ask Us Urgently to Restore Services

     >**Required Scope(s):** safety:update

    **Legal obligations attach to this endpoint.** Read the End users safety
    help page before you use it.

    For an end user whose service is restricted, suspended or disconnected
    and who is at risk because of domestic, family or sexual violence. We are
    alerted at once and restore their services as a matter of urgency, even
    while your own account is suspended. This is the one change a suspended
    account can still make.

    There is no body. Don't send us who they are or why. We open an Urgent
    ticket that gives only their number.

    Asking again while a request is open returns that request, with 200. The
    call answers 409 when only your own suspension holds them: call
    `POST /end-users/{endUser}/reactivate`, which is faster.

    Args:
        end_user (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RequestEndUserSafetyReversalResponse200 | RequestEndUserSafetyReversalResponse201
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
idempotency_key=idempotency_key,

    )).parsed
