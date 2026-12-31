from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.remove_end_user_safety_representative_body import RemoveEndUserSafetyRepresentativeBody
from ...models.remove_end_user_safety_representative_response_200 import RemoveEndUserSafetyRepresentativeResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    record_id: str,
    rep_id: str,
    *,
    body: RemoveEndUserSafetyRepresentativeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/safety-records/{record_id}/representatives/{rep_id}/remove".format(end_user=quote(str(end_user), safe=""),record_id=quote(str(record_id), safe=""),rep_id=quote(str(rep_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RemoveEndUserSafetyRepresentativeResponse200 | None:
    if response.status_code == 200:
        response_200 = RemoveEndUserSafetyRepresentativeResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | RemoveEndUserSafetyRepresentativeResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    record_id: str,
    rep_id: str,
    *,
    client: AuthenticatedClient,
    body: RemoveEndUserSafetyRepresentativeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RemoveEndUserSafetyRepresentativeResponse200]:
    """ Remove a Representative from a Safety Record

     >**Required Scope(s):** safety:update, end-users:update

    **Legal obligations attach to this endpoint.** Read the End users safety
    help page before you use it.

    Ends the representative's authority at once and records the decision as
    `removed`. We don't tell them. We email the end user that they no longer
    act for them. A portal login their appointment gave them closes too. Any
    other login they have stays open unless `closeLogin` is true:
    `hasPortalLogin` on the answer says whether they still have one. The call
    answers 409 on a closed record, and for a representative already removed.

    Args:
        end_user (str):
        record_id (str):
        rep_id (str):
        idempotency_key (str | Unset):
        body (RemoveEndUserSafetyRepresentativeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RemoveEndUserSafetyRepresentativeResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
record_id=record_id,
rep_id=rep_id,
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
    rep_id: str,
    *,
    client: AuthenticatedClient,
    body: RemoveEndUserSafetyRepresentativeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | RemoveEndUserSafetyRepresentativeResponse200 | None:
    """ Remove a Representative from a Safety Record

     >**Required Scope(s):** safety:update, end-users:update

    **Legal obligations attach to this endpoint.** Read the End users safety
    help page before you use it.

    Ends the representative's authority at once and records the decision as
    `removed`. We don't tell them. We email the end user that they no longer
    act for them. A portal login their appointment gave them closes too. Any
    other login they have stays open unless `closeLogin` is true:
    `hasPortalLogin` on the answer says whether they still have one. The call
    answers 409 on a closed record, and for a representative already removed.

    Args:
        end_user (str):
        record_id (str):
        rep_id (str):
        idempotency_key (str | Unset):
        body (RemoveEndUserSafetyRepresentativeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RemoveEndUserSafetyRepresentativeResponse200
     """


    return sync_detailed(
        end_user=end_user,
record_id=record_id,
rep_id=rep_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    record_id: str,
    rep_id: str,
    *,
    client: AuthenticatedClient,
    body: RemoveEndUserSafetyRepresentativeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RemoveEndUserSafetyRepresentativeResponse200]:
    """ Remove a Representative from a Safety Record

     >**Required Scope(s):** safety:update, end-users:update

    **Legal obligations attach to this endpoint.** Read the End users safety
    help page before you use it.

    Ends the representative's authority at once and records the decision as
    `removed`. We don't tell them. We email the end user that they no longer
    act for them. A portal login their appointment gave them closes too. Any
    other login they have stays open unless `closeLogin` is true:
    `hasPortalLogin` on the answer says whether they still have one. The call
    answers 409 on a closed record, and for a representative already removed.

    Args:
        end_user (str):
        record_id (str):
        rep_id (str):
        idempotency_key (str | Unset):
        body (RemoveEndUserSafetyRepresentativeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RemoveEndUserSafetyRepresentativeResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
record_id=record_id,
rep_id=rep_id,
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
    rep_id: str,
    *,
    client: AuthenticatedClient,
    body: RemoveEndUserSafetyRepresentativeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | RemoveEndUserSafetyRepresentativeResponse200 | None:
    """ Remove a Representative from a Safety Record

     >**Required Scope(s):** safety:update, end-users:update

    **Legal obligations attach to this endpoint.** Read the End users safety
    help page before you use it.

    Ends the representative's authority at once and records the decision as
    `removed`. We don't tell them. We email the end user that they no longer
    act for them. A portal login their appointment gave them closes too. Any
    other login they have stays open unless `closeLogin` is true:
    `hasPortalLogin` on the answer says whether they still have one. The call
    answers 409 on a closed record, and for a representative already removed.

    Args:
        end_user (str):
        record_id (str):
        rep_id (str):
        idempotency_key (str | Unset):
        body (RemoveEndUserSafetyRepresentativeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RemoveEndUserSafetyRepresentativeResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
record_id=record_id,
rep_id=rep_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
