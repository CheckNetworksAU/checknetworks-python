from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_end_user_agreement_body import CreateEndUserAgreementBody
from ...models.create_end_user_agreement_response_201 import CreateEndUserAgreementResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: CreateEndUserAgreementBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/agreements".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateEndUserAgreementResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateEndUserAgreementResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateEndUserAgreementResponse201 | Error]:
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
    body: CreateEndUserAgreementBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserAgreementResponse201 | Error]:
    """ Record an End User's Agreement

     >**Required Scope(s):** end-users:update

    Records that the end user agreed to a contract with you on one of their
    services. The TCP Code asks you to keep this record for the contract's
    term and 2 years after, or 2 years after it is cancelled. We keep it
    until 2 years after the service ends.

    Add the signed contract, email or recording with
    `POST /end-users/{endUser}/agreements/{agreementId}/files`. A record
    can't be changed once made. Withdraw one saved in error with
    `POST /end-users/{endUser}/agreements/{agreementId}/withdraw`. We audit
    the call, naming this key.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserAgreementBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserAgreementResponse201 | Error]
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
    body: CreateEndUserAgreementBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserAgreementResponse201 | Error | None:
    """ Record an End User's Agreement

     >**Required Scope(s):** end-users:update

    Records that the end user agreed to a contract with you on one of their
    services. The TCP Code asks you to keep this record for the contract's
    term and 2 years after, or 2 years after it is cancelled. We keep it
    until 2 years after the service ends.

    Add the signed contract, email or recording with
    `POST /end-users/{endUser}/agreements/{agreementId}/files`. A record
    can't be changed once made. Withdraw one saved in error with
    `POST /end-users/{endUser}/agreements/{agreementId}/withdraw`. We audit
    the call, naming this key.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserAgreementBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserAgreementResponse201 | Error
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
    body: CreateEndUserAgreementBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserAgreementResponse201 | Error]:
    """ Record an End User's Agreement

     >**Required Scope(s):** end-users:update

    Records that the end user agreed to a contract with you on one of their
    services. The TCP Code asks you to keep this record for the contract's
    term and 2 years after, or 2 years after it is cancelled. We keep it
    until 2 years after the service ends.

    Add the signed contract, email or recording with
    `POST /end-users/{endUser}/agreements/{agreementId}/files`. A record
    can't be changed once made. Withdraw one saved in error with
    `POST /end-users/{endUser}/agreements/{agreementId}/withdraw`. We audit
    the call, naming this key.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserAgreementBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserAgreementResponse201 | Error]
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
    body: CreateEndUserAgreementBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserAgreementResponse201 | Error | None:
    """ Record an End User's Agreement

     >**Required Scope(s):** end-users:update

    Records that the end user agreed to a contract with you on one of their
    services. The TCP Code asks you to keep this record for the contract's
    term and 2 years after, or 2 years after it is cancelled. We keep it
    until 2 years after the service ends.

    Add the signed contract, email or recording with
    `POST /end-users/{endUser}/agreements/{agreementId}/files`. A record
    can't be changed once made. Withdraw one saved in error with
    `POST /end-users/{endUser}/agreements/{agreementId}/withdraw`. We audit
    the call, naming this key.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserAgreementBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserAgreementResponse201 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
