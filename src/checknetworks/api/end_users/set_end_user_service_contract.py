from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_end_user_service_contract_body import SetEndUserServiceContractBody
from ...models.set_end_user_service_contract_response_200 import SetEndUserServiceContractResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    assignment_id: UUID,
    *,
    body: SetEndUserServiceContractBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/end-users/{end_user}/services/{assignment_id}/contract".format(end_user=quote(str(end_user), safe=""),assignment_id=quote(str(assignment_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SetEndUserServiceContractResponse200 | None:
    if response.status_code == 200:
        response_200 = SetEndUserServiceContractResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SetEndUserServiceContractResponse200]:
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
    body: SetEndUserServiceContractBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetEndUserServiceContractResponse200]:
    """ Record Your Contract on an End User's Service

     >**Required Scope(s):** end-users:update

    Records your own contract with the end user on this service, or corrects
    the one on record. Their portal then shows them when it started, and
    with a term, the day it ends and that an early-termination charge may
    apply. With nothing recorded, their portal says nothing about a contract.

    Args:
        end_user (str):
        assignment_id (UUID):
        idempotency_key (str | Unset):
        body (SetEndUserServiceContractBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetEndUserServiceContractResponse200]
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
    body: SetEndUserServiceContractBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetEndUserServiceContractResponse200 | None:
    """ Record Your Contract on an End User's Service

     >**Required Scope(s):** end-users:update

    Records your own contract with the end user on this service, or corrects
    the one on record. Their portal then shows them when it started, and
    with a term, the day it ends and that an early-termination charge may
    apply. With nothing recorded, their portal says nothing about a contract.

    Args:
        end_user (str):
        assignment_id (UUID):
        idempotency_key (str | Unset):
        body (SetEndUserServiceContractBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetEndUserServiceContractResponse200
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
    body: SetEndUserServiceContractBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetEndUserServiceContractResponse200]:
    """ Record Your Contract on an End User's Service

     >**Required Scope(s):** end-users:update

    Records your own contract with the end user on this service, or corrects
    the one on record. Their portal then shows them when it started, and
    with a term, the day it ends and that an early-termination charge may
    apply. With nothing recorded, their portal says nothing about a contract.

    Args:
        end_user (str):
        assignment_id (UUID):
        idempotency_key (str | Unset):
        body (SetEndUserServiceContractBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetEndUserServiceContractResponse200]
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
    body: SetEndUserServiceContractBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetEndUserServiceContractResponse200 | None:
    """ Record Your Contract on an End User's Service

     >**Required Scope(s):** end-users:update

    Records your own contract with the end user on this service, or corrects
    the one on record. Their portal then shows them when it started, and
    with a term, the day it ends and that an early-termination charge may
    apply. With nothing recorded, their portal says nothing about a contract.

    Args:
        end_user (str):
        assignment_id (UUID):
        idempotency_key (str | Unset):
        body (SetEndUserServiceContractBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetEndUserServiceContractResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
assignment_id=assignment_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
