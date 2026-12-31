from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.correct_end_user_deposit_amount_body import CorrectEndUserDepositAmountBody
from ...models.correct_end_user_deposit_amount_response_200 import CorrectEndUserDepositAmountResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    deposit_id: UUID,
    *,
    body: CorrectEndUserDepositAmountBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/credit-records/deposits/{deposit_id}/correct-amount".format(end_user=quote(str(end_user), safe=""),deposit_id=quote(str(deposit_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CorrectEndUserDepositAmountResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = CorrectEndUserDepositAmountResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CorrectEndUserDepositAmountResponse200 | Error]:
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
    body: CorrectEndUserDepositAmountBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CorrectEndUserDepositAmountResponse200 | Error]:
    """ Correct a Deposit's Amount

     >**Required Scope(s):** credit-records:update

    Corrects a security deposit's amount that was typed wrongly. It changes
    the record only. If the end user really paid you the larger amount, you
    still owe them the difference.

    `remaining` is worked out again from the new amount. Work out any interest
    you repay on it too. A notice of use already given stands, with its dates,
    and is cleared if nothing is left to use.

    An amount below what you have already used is refused, and so is any change
    once you have recorded the repayment. `amountCorrections` keeps the old and
    new amounts, when, by whom and why. We audit the call, naming this key.

    Args:
        end_user (str):
        deposit_id (UUID):
        idempotency_key (str | Unset):
        body (CorrectEndUserDepositAmountBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CorrectEndUserDepositAmountResponse200 | Error]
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
    body: CorrectEndUserDepositAmountBody,
    idempotency_key: str | Unset = UNSET,

) -> CorrectEndUserDepositAmountResponse200 | Error | None:
    """ Correct a Deposit's Amount

     >**Required Scope(s):** credit-records:update

    Corrects a security deposit's amount that was typed wrongly. It changes
    the record only. If the end user really paid you the larger amount, you
    still owe them the difference.

    `remaining` is worked out again from the new amount. Work out any interest
    you repay on it too. A notice of use already given stands, with its dates,
    and is cleared if nothing is left to use.

    An amount below what you have already used is refused, and so is any change
    once you have recorded the repayment. `amountCorrections` keeps the old and
    new amounts, when, by whom and why. We audit the call, naming this key.

    Args:
        end_user (str):
        deposit_id (UUID):
        idempotency_key (str | Unset):
        body (CorrectEndUserDepositAmountBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CorrectEndUserDepositAmountResponse200 | Error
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
    body: CorrectEndUserDepositAmountBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CorrectEndUserDepositAmountResponse200 | Error]:
    """ Correct a Deposit's Amount

     >**Required Scope(s):** credit-records:update

    Corrects a security deposit's amount that was typed wrongly. It changes
    the record only. If the end user really paid you the larger amount, you
    still owe them the difference.

    `remaining` is worked out again from the new amount. Work out any interest
    you repay on it too. A notice of use already given stands, with its dates,
    and is cleared if nothing is left to use.

    An amount below what you have already used is refused, and so is any change
    once you have recorded the repayment. `amountCorrections` keeps the old and
    new amounts, when, by whom and why. We audit the call, naming this key.

    Args:
        end_user (str):
        deposit_id (UUID):
        idempotency_key (str | Unset):
        body (CorrectEndUserDepositAmountBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CorrectEndUserDepositAmountResponse200 | Error]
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
    body: CorrectEndUserDepositAmountBody,
    idempotency_key: str | Unset = UNSET,

) -> CorrectEndUserDepositAmountResponse200 | Error | None:
    """ Correct a Deposit's Amount

     >**Required Scope(s):** credit-records:update

    Corrects a security deposit's amount that was typed wrongly. It changes
    the record only. If the end user really paid you the larger amount, you
    still owe them the difference.

    `remaining` is worked out again from the new amount. Work out any interest
    you repay on it too. A notice of use already given stands, with its dates,
    and is cleared if nothing is left to use.

    An amount below what you have already used is refused, and so is any change
    once you have recorded the repayment. `amountCorrections` keeps the old and
    new amounts, when, by whom and why. We audit the call, naming this key.

    Args:
        end_user (str):
        deposit_id (UUID):
        idempotency_key (str | Unset):
        body (CorrectEndUserDepositAmountBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CorrectEndUserDepositAmountResponse200 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
deposit_id=deposit_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
