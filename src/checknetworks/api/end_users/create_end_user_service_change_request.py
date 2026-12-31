from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_end_user_service_change_request_body import CreateEndUserServiceChangeRequestBody
from ...models.create_end_user_service_change_request_response_201 import CreateEndUserServiceChangeRequestResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    assignment_id: UUID,
    *,
    body: CreateEndUserServiceChangeRequestBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/services/{assignment_id}/change-requests".format(end_user=quote(str(end_user), safe=""),assignment_id=quote(str(assignment_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateEndUserServiceChangeRequestResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateEndUserServiceChangeRequestResponse201.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateEndUserServiceChangeRequestResponse201 | Error]:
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
    body: CreateEndUserServiceChangeRequestBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserServiceChangeRequestResponse201 | Error]:
    """ Send a Change an End User Asks For

     >**Required Scope(s):** end-users:update

    Limit: 30 per minute for the account (carrier write).

    Sends one change on the end user's service as one of their logins, the
    same as Request a Change in the end-user portal. Read what the login is
    offered from
    `GET /end-users/{endUser}/services/{assignmentId}/change-options` first.
    A change the login is not offered answers 422 on `action`.

    `outcome` says what happened:

    - `requested`: it reached you as a ticket, named in `ticketRef`. Nothing
      is ordered.
    - `ordered`: the plan change is placed with the carrier. There is no
      ticket. It is recorded as their agreement to the new plan, on
      `GET /end-users/{endUser}/agreements`.
    - `notice`: their cancellation notice is lodged, dated today, in the
      ticket named. The service is not disconnected.

    A plan change set to Acts at Once is `requested` when there is a charge to
    leave the contract, or when the service has no other plan on offer. Moving
    address and adding a service are always `requested`.

    Args:
        end_user (str):
        assignment_id (UUID):
        idempotency_key (str | Unset):
        body (CreateEndUserServiceChangeRequestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserServiceChangeRequestResponse201 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
assignment_id=assignment_id,
body=body,
idempotency_key=idempotency_key,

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
    body: CreateEndUserServiceChangeRequestBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserServiceChangeRequestResponse201 | Error | None:
    """ Send a Change an End User Asks For

     >**Required Scope(s):** end-users:update

    Limit: 30 per minute for the account (carrier write).

    Sends one change on the end user's service as one of their logins, the
    same as Request a Change in the end-user portal. Read what the login is
    offered from
    `GET /end-users/{endUser}/services/{assignmentId}/change-options` first.
    A change the login is not offered answers 422 on `action`.

    `outcome` says what happened:

    - `requested`: it reached you as a ticket, named in `ticketRef`. Nothing
      is ordered.
    - `ordered`: the plan change is placed with the carrier. There is no
      ticket. It is recorded as their agreement to the new plan, on
      `GET /end-users/{endUser}/agreements`.
    - `notice`: their cancellation notice is lodged, dated today, in the
      ticket named. The service is not disconnected.

    A plan change set to Acts at Once is `requested` when there is a charge to
    leave the contract, or when the service has no other plan on offer. Moving
    address and adding a service are always `requested`.

    Args:
        end_user (str):
        assignment_id (UUID):
        idempotency_key (str | Unset):
        body (CreateEndUserServiceChangeRequestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserServiceChangeRequestResponse201 | Error
     """


    return sync_detailed(
        end_user=end_user,
assignment_id=assignment_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    assignment_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserServiceChangeRequestBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserServiceChangeRequestResponse201 | Error]:
    """ Send a Change an End User Asks For

     >**Required Scope(s):** end-users:update

    Limit: 30 per minute for the account (carrier write).

    Sends one change on the end user's service as one of their logins, the
    same as Request a Change in the end-user portal. Read what the login is
    offered from
    `GET /end-users/{endUser}/services/{assignmentId}/change-options` first.
    A change the login is not offered answers 422 on `action`.

    `outcome` says what happened:

    - `requested`: it reached you as a ticket, named in `ticketRef`. Nothing
      is ordered.
    - `ordered`: the plan change is placed with the carrier. There is no
      ticket. It is recorded as their agreement to the new plan, on
      `GET /end-users/{endUser}/agreements`.
    - `notice`: their cancellation notice is lodged, dated today, in the
      ticket named. The service is not disconnected.

    A plan change set to Acts at Once is `requested` when there is a charge to
    leave the contract, or when the service has no other plan on offer. Moving
    address and adding a service are always `requested`.

    Args:
        end_user (str):
        assignment_id (UUID):
        idempotency_key (str | Unset):
        body (CreateEndUserServiceChangeRequestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserServiceChangeRequestResponse201 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
assignment_id=assignment_id,
body=body,
idempotency_key=idempotency_key,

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
    body: CreateEndUserServiceChangeRequestBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserServiceChangeRequestResponse201 | Error | None:
    """ Send a Change an End User Asks For

     >**Required Scope(s):** end-users:update

    Limit: 30 per minute for the account (carrier write).

    Sends one change on the end user's service as one of their logins, the
    same as Request a Change in the end-user portal. Read what the login is
    offered from
    `GET /end-users/{endUser}/services/{assignmentId}/change-options` first.
    A change the login is not offered answers 422 on `action`.

    `outcome` says what happened:

    - `requested`: it reached you as a ticket, named in `ticketRef`. Nothing
      is ordered.
    - `ordered`: the plan change is placed with the carrier. There is no
      ticket. It is recorded as their agreement to the new plan, on
      `GET /end-users/{endUser}/agreements`.
    - `notice`: their cancellation notice is lodged, dated today, in the
      ticket named. The service is not disconnected.

    A plan change set to Acts at Once is `requested` when there is a charge to
    leave the contract, or when the service has no other plan on offer. Moving
    address and adding a service are always `requested`.

    Args:
        end_user (str):
        assignment_id (UUID):
        idempotency_key (str | Unset):
        body (CreateEndUserServiceChangeRequestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserServiceChangeRequestResponse201 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
assignment_id=assignment_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
