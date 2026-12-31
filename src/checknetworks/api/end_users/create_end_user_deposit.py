from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_end_user_deposit_body import CreateEndUserDepositBody
from ...models.create_end_user_deposit_response_201 import CreateEndUserDepositResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: CreateEndUserDepositBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/credit-records/deposits".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateEndUserDepositResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateEndUserDepositResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateEndUserDepositResponse201 | Error]:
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
    body: CreateEndUserDepositBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserDepositResponse201 | Error]:
    """ Record a Security Deposit

     >**Required Scope(s):** credit-records:update

    Records a security deposit you received from the end user. You hold the
    money: this moves none, and changes no balance.

    The TCP Code allows a deposit only on the result of a credit assessment.
    Before you receive it, they must agree when you may keep it, and have
    your written advice on repayment, interest and the account it goes to. So
    `receivedOn` can't be before the assessment, `forfeitureAgreedOn` or
    `repaymentAdvisedOn`. We audit the call.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserDepositBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserDepositResponse201 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
body=body,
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
    body: CreateEndUserDepositBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserDepositResponse201 | Error | None:
    """ Record a Security Deposit

     >**Required Scope(s):** credit-records:update

    Records a security deposit you received from the end user. You hold the
    money: this moves none, and changes no balance.

    The TCP Code allows a deposit only on the result of a credit assessment.
    Before you receive it, they must agree when you may keep it, and have
    your written advice on repayment, interest and the account it goes to. So
    `receivedOn` can't be before the assessment, `forfeitureAgreedOn` or
    `repaymentAdvisedOn`. We audit the call.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserDepositBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserDepositResponse201 | Error
     """


    return sync_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserDepositBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserDepositResponse201 | Error]:
    """ Record a Security Deposit

     >**Required Scope(s):** credit-records:update

    Records a security deposit you received from the end user. You hold the
    money: this moves none, and changes no balance.

    The TCP Code allows a deposit only on the result of a credit assessment.
    Before you receive it, they must agree when you may keep it, and have
    your written advice on repayment, interest and the account it goes to. So
    `receivedOn` can't be before the assessment, `forfeitureAgreedOn` or
    `repaymentAdvisedOn`. We audit the call.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserDepositBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserDepositResponse201 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
body=body,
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
    body: CreateEndUserDepositBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserDepositResponse201 | Error | None:
    """ Record a Security Deposit

     >**Required Scope(s):** credit-records:update

    Records a security deposit you received from the end user. You hold the
    money: this moves none, and changes no balance.

    The TCP Code allows a deposit only on the result of a credit assessment.
    Before you receive it, they must agree when you may keep it, and have
    your written advice on repayment, interest and the account it goes to. So
    `receivedOn` can't be before the assessment, `forfeitureAgreedOn` or
    `repaymentAdvisedOn`. We audit the call.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserDepositBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserDepositResponse201 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
