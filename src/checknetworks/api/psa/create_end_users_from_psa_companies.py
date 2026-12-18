from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_end_users_from_psa_companies_body import CreateEndUsersFromPsaCompaniesBody
from ...models.create_end_users_from_psa_companies_response_201 import CreateEndUsersFromPsaCompaniesResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateEndUsersFromPsaCompaniesBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/integrations/psa/companies/end-users",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateEndUsersFromPsaCompaniesResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateEndUsersFromPsaCompaniesResponse201.from_dict(response.json())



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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateEndUsersFromPsaCompaniesResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateEndUsersFromPsaCompaniesBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUsersFromPsaCompaniesResponse201 | Error]:
    """ Create End Users from PSA Companies

     >**Required Scope(s):** integrations:update, end-users:create

    Makes an end user from each company you name, linked to it. As the
    portal does, an end user you already have is matched first and linked
    instead: the one whose external reference is the company's reference,
    else the only one with the company's name. A company your PSA does not
    have, or one already linked, is listed in `skipped`. Up to 50 companies
    a call.

    It answers `409` while no PSA is connected.

    Args:
        idempotency_key (str | Unset):
        body (CreateEndUsersFromPsaCompaniesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUsersFromPsaCompaniesResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: CreateEndUsersFromPsaCompaniesBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUsersFromPsaCompaniesResponse201 | Error | None:
    """ Create End Users from PSA Companies

     >**Required Scope(s):** integrations:update, end-users:create

    Makes an end user from each company you name, linked to it. As the
    portal does, an end user you already have is matched first and linked
    instead: the one whose external reference is the company's reference,
    else the only one with the company's name. A company your PSA does not
    have, or one already linked, is listed in `skipped`. Up to 50 companies
    a call.

    It answers `409` while no PSA is connected.

    Args:
        idempotency_key (str | Unset):
        body (CreateEndUsersFromPsaCompaniesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUsersFromPsaCompaniesResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateEndUsersFromPsaCompaniesBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUsersFromPsaCompaniesResponse201 | Error]:
    """ Create End Users from PSA Companies

     >**Required Scope(s):** integrations:update, end-users:create

    Makes an end user from each company you name, linked to it. As the
    portal does, an end user you already have is matched first and linked
    instead: the one whose external reference is the company's reference,
    else the only one with the company's name. A company your PSA does not
    have, or one already linked, is listed in `skipped`. Up to 50 companies
    a call.

    It answers `409` while no PSA is connected.

    Args:
        idempotency_key (str | Unset):
        body (CreateEndUsersFromPsaCompaniesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUsersFromPsaCompaniesResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateEndUsersFromPsaCompaniesBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUsersFromPsaCompaniesResponse201 | Error | None:
    """ Create End Users from PSA Companies

     >**Required Scope(s):** integrations:update, end-users:create

    Makes an end user from each company you name, linked to it. As the
    portal does, an end user you already have is matched first and linked
    instead: the one whose external reference is the company's reference,
    else the only one with the company's name. A company your PSA does not
    have, or one already linked, is listed in `skipped`. Up to 50 companies
    a call.

    It answers `409` while no PSA is connected.

    Args:
        idempotency_key (str | Unset):
        body (CreateEndUsersFromPsaCompaniesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUsersFromPsaCompaniesResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
