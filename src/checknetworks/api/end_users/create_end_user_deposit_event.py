from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_end_user_deposit_event_body import CreateEndUserDepositEventBody
from ...models.create_end_user_deposit_event_response_200 import CreateEndUserDepositEventResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    deposit_id: UUID,
    *,
    body: CreateEndUserDepositEventBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/credit-records/deposits/{deposit_id}/events".format(end_user=quote(str(end_user), safe=""),deposit_id=quote(str(deposit_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateEndUserDepositEventResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = CreateEndUserDepositEventResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateEndUserDepositEventResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    deposit_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserDepositEventBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserDepositEventResponse200 | Error]:
    """ Record a Deposit's Notice, Use or Repayment

     >**Required Scope(s):** credit-records:update

    Records what happened to a security deposit. It moves no money and sends
    the end user nothing.

    - `notice`: you told them you will use it, and that they have 5 working
      days to pay instead. `usableFrom` is then the first day you can.
    - `use`: you used `amount` of it. Each use needs its own notice.
    - `termsMet`: they met its terms, so it is due back.
    - `repaid`: you repaid `amount`, all that was left and any interest.

    We audit the call.

    Args:
        end_user (str):
        deposit_id (UUID):
        idempotency_key (str | Unset):
        body (CreateEndUserDepositEventBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserDepositEventResponse200 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
deposit_id=deposit_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    deposit_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserDepositEventBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserDepositEventResponse200 | Error | None:
    """ Record a Deposit's Notice, Use or Repayment

     >**Required Scope(s):** credit-records:update

    Records what happened to a security deposit. It moves no money and sends
    the end user nothing.

    - `notice`: you told them you will use it, and that they have 5 working
      days to pay instead. `usableFrom` is then the first day you can.
    - `use`: you used `amount` of it. Each use needs its own notice.
    - `termsMet`: they met its terms, so it is due back.
    - `repaid`: you repaid `amount`, all that was left and any interest.

    We audit the call.

    Args:
        end_user (str):
        deposit_id (UUID):
        idempotency_key (str | Unset):
        body (CreateEndUserDepositEventBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserDepositEventResponse200 | Error
     """


    return sync_detailed(
        end_user=end_user,
deposit_id=deposit_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    deposit_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserDepositEventBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserDepositEventResponse200 | Error]:
    """ Record a Deposit's Notice, Use or Repayment

     >**Required Scope(s):** credit-records:update

    Records what happened to a security deposit. It moves no money and sends
    the end user nothing.

    - `notice`: you told them you will use it, and that they have 5 working
      days to pay instead. `usableFrom` is then the first day you can.
    - `use`: you used `amount` of it. Each use needs its own notice.
    - `termsMet`: they met its terms, so it is due back.
    - `repaid`: you repaid `amount`, all that was left and any interest.

    We audit the call.

    Args:
        end_user (str):
        deposit_id (UUID):
        idempotency_key (str | Unset):
        body (CreateEndUserDepositEventBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserDepositEventResponse200 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
deposit_id=deposit_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    deposit_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserDepositEventBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserDepositEventResponse200 | Error | None:
    """ Record a Deposit's Notice, Use or Repayment

     >**Required Scope(s):** credit-records:update

    Records what happened to a security deposit. It moves no money and sends
    the end user nothing.

    - `notice`: you told them you will use it, and that they have 5 working
      days to pay instead. `usableFrom` is then the first day you can.
    - `use`: you used `amount` of it. Each use needs its own notice.
    - `termsMet`: they met its terms, so it is due back.
    - `repaid`: you repaid `amount`, all that was left and any interest.

    We audit the call.

    Args:
        end_user (str):
        deposit_id (UUID):
        idempotency_key (str | Unset):
        body (CreateEndUserDepositEventBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserDepositEventResponse200 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
deposit_id=deposit_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
