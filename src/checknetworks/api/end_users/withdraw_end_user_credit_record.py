from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.withdraw_end_user_credit_record_body import WithdrawEndUserCreditRecordBody
from ...models.withdraw_end_user_credit_record_response_200 import WithdrawEndUserCreditRecordResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    record_id: UUID,
    *,
    body: WithdrawEndUserCreditRecordBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/credit-records/{record_id}/withdraw".format(end_user=quote(str(end_user), safe=""),record_id=quote(str(record_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | WithdrawEndUserCreditRecordResponse200 | None:
    if response.status_code == 200:
        response_200 = WithdrawEndUserCreditRecordResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | WithdrawEndUserCreditRecordResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    record_id: UUID,
    *,
    client: AuthenticatedClient,
    body: WithdrawEndUserCreditRecordBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | WithdrawEndUserCreditRecordResponse200]:
    """ Withdraw a Credit Record

     >**Required Scope(s):** credit-records:update

    Withdraws a credit assessment, guarantor or deposit saved in error, such
    as one with the wrong person's file. We delete the record and its files
    for good. You keep its kind, when it was withdrawn, by whom and why, under
    `withdrawn` in `GET /end-users/{endUser}/credit-records`. It doesn't end a
    guarantee or repay a deposit.

    A deposit you still hold money from is refused unless `replacedBy` names
    the deposit record that now accounts for it. Record it correctly first, on
    this end user or the right one, or record its repayment.

    An assessment that a deposit is based on is refused until the end user has
    another, dated on or before the day you received the deposit. The deposit
    then moves to it. We audit the call, naming this key.

    Args:
        end_user (str):
        record_id (UUID):
        idempotency_key (str | Unset):
        body (WithdrawEndUserCreditRecordBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WithdrawEndUserCreditRecordResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
record_id=record_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    record_id: UUID,
    *,
    client: AuthenticatedClient,
    body: WithdrawEndUserCreditRecordBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | WithdrawEndUserCreditRecordResponse200 | None:
    """ Withdraw a Credit Record

     >**Required Scope(s):** credit-records:update

    Withdraws a credit assessment, guarantor or deposit saved in error, such
    as one with the wrong person's file. We delete the record and its files
    for good. You keep its kind, when it was withdrawn, by whom and why, under
    `withdrawn` in `GET /end-users/{endUser}/credit-records`. It doesn't end a
    guarantee or repay a deposit.

    A deposit you still hold money from is refused unless `replacedBy` names
    the deposit record that now accounts for it. Record it correctly first, on
    this end user or the right one, or record its repayment.

    An assessment that a deposit is based on is refused until the end user has
    another, dated on or before the day you received the deposit. The deposit
    then moves to it. We audit the call, naming this key.

    Args:
        end_user (str):
        record_id (UUID):
        idempotency_key (str | Unset):
        body (WithdrawEndUserCreditRecordBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WithdrawEndUserCreditRecordResponse200
     """


    return sync_detailed(
        end_user=end_user,
record_id=record_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    record_id: UUID,
    *,
    client: AuthenticatedClient,
    body: WithdrawEndUserCreditRecordBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | WithdrawEndUserCreditRecordResponse200]:
    """ Withdraw a Credit Record

     >**Required Scope(s):** credit-records:update

    Withdraws a credit assessment, guarantor or deposit saved in error, such
    as one with the wrong person's file. We delete the record and its files
    for good. You keep its kind, when it was withdrawn, by whom and why, under
    `withdrawn` in `GET /end-users/{endUser}/credit-records`. It doesn't end a
    guarantee or repay a deposit.

    A deposit you still hold money from is refused unless `replacedBy` names
    the deposit record that now accounts for it. Record it correctly first, on
    this end user or the right one, or record its repayment.

    An assessment that a deposit is based on is refused until the end user has
    another, dated on or before the day you received the deposit. The deposit
    then moves to it. We audit the call, naming this key.

    Args:
        end_user (str):
        record_id (UUID):
        idempotency_key (str | Unset):
        body (WithdrawEndUserCreditRecordBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WithdrawEndUserCreditRecordResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
record_id=record_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    record_id: UUID,
    *,
    client: AuthenticatedClient,
    body: WithdrawEndUserCreditRecordBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | WithdrawEndUserCreditRecordResponse200 | None:
    """ Withdraw a Credit Record

     >**Required Scope(s):** credit-records:update

    Withdraws a credit assessment, guarantor or deposit saved in error, such
    as one with the wrong person's file. We delete the record and its files
    for good. You keep its kind, when it was withdrawn, by whom and why, under
    `withdrawn` in `GET /end-users/{endUser}/credit-records`. It doesn't end a
    guarantee or repay a deposit.

    A deposit you still hold money from is refused unless `replacedBy` names
    the deposit record that now accounts for it. Record it correctly first, on
    this end user or the right one, or record its repayment.

    An assessment that a deposit is based on is refused until the end user has
    another, dated on or before the day you received the deposit. The deposit
    then moves to it. We audit the call, naming this key.

    Args:
        end_user (str):
        record_id (UUID):
        idempotency_key (str | Unset):
        body (WithdrawEndUserCreditRecordBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WithdrawEndUserCreditRecordResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
record_id=record_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
