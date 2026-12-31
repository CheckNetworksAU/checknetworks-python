from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_end_user_safety_agreed_action_body import UpdateEndUserSafetyAgreedActionBody
from ...models.update_end_user_safety_agreed_action_response_200 import UpdateEndUserSafetyAgreedActionResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    record_id: str,
    action_id: str,
    *,
    body: UpdateEndUserSafetyAgreedActionBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/end-users/{end_user}/safety-records/{record_id}/agreed-actions/{action_id}".format(end_user=quote(str(end_user), safe=""),record_id=quote(str(record_id), safe=""),action_id=quote(str(action_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateEndUserSafetyAgreedActionResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateEndUserSafetyAgreedActionResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateEndUserSafetyAgreedActionResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    record_id: str,
    action_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateEndUserSafetyAgreedActionBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateEndUserSafetyAgreedActionResponse200]:
    """ Change an Agreed Action on a Safety Record

     >**Required Scope(s):** safety:update

    **Legal obligations attach to this endpoint.** Read the End users safety
    help page before you use it.

    Changes the action when circumstances change, or records that it is done
    with `doneOn`. A field you leave out stays as it is. A closed record is
    not changed, and the call answers 409.

    Args:
        end_user (str):
        record_id (str):
        action_id (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserSafetyAgreedActionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateEndUserSafetyAgreedActionResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
record_id=record_id,
action_id=action_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    record_id: str,
    action_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateEndUserSafetyAgreedActionBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateEndUserSafetyAgreedActionResponse200 | None:
    """ Change an Agreed Action on a Safety Record

     >**Required Scope(s):** safety:update

    **Legal obligations attach to this endpoint.** Read the End users safety
    help page before you use it.

    Changes the action when circumstances change, or records that it is done
    with `doneOn`. A field you leave out stays as it is. A closed record is
    not changed, and the call answers 409.

    Args:
        end_user (str):
        record_id (str):
        action_id (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserSafetyAgreedActionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateEndUserSafetyAgreedActionResponse200
     """


    return sync_detailed(
        end_user=end_user,
record_id=record_id,
action_id=action_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    record_id: str,
    action_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateEndUserSafetyAgreedActionBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateEndUserSafetyAgreedActionResponse200]:
    """ Change an Agreed Action on a Safety Record

     >**Required Scope(s):** safety:update

    **Legal obligations attach to this endpoint.** Read the End users safety
    help page before you use it.

    Changes the action when circumstances change, or records that it is done
    with `doneOn`. A field you leave out stays as it is. A closed record is
    not changed, and the call answers 409.

    Args:
        end_user (str):
        record_id (str):
        action_id (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserSafetyAgreedActionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateEndUserSafetyAgreedActionResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
record_id=record_id,
action_id=action_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    record_id: str,
    action_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateEndUserSafetyAgreedActionBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateEndUserSafetyAgreedActionResponse200 | None:
    """ Change an Agreed Action on a Safety Record

     >**Required Scope(s):** safety:update

    **Legal obligations attach to this endpoint.** Read the End users safety
    help page before you use it.

    Changes the action when circumstances change, or records that it is done
    with `doneOn`. A field you leave out stays as it is. A closed record is
    not changed, and the call answers 409.

    Args:
        end_user (str):
        record_id (str):
        action_id (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserSafetyAgreedActionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateEndUserSafetyAgreedActionResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
record_id=record_id,
action_id=action_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
