from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_end_user_portal_domain_verify_response_200 import PostEndUserPortalDomainVerifyResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    json_brand: str | Unset = UNSET
    if not isinstance(brand, Unset):
        json_brand = str(brand)
    params["brand"] = json_brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-user-portal/domain/verify",
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostEndUserPortalDomainVerifyResponse200 | None:
    if response.status_code == 200:
        response_200 = PostEndUserPortalDomainVerifyResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostEndUserPortalDomainVerifyResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostEndUserPortalDomainVerifyResponse200]:
    """ Verify End-User Portal Domain

     >**Required Scope(s):** account:update

    Limit: 5 per minute for the account (domain verify), as each call makes DNS lookups.

    Checks the claimed domain's DNS records now. When both pass, the domain
    is verified and the end-user portal answers on it. Otherwise the
    response says which record is missing. It answers 404 when no claim is
    waiting to be verified.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostEndUserPortalDomainVerifyResponse200]
     """


    kwargs = _get_kwargs(
        brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostEndUserPortalDomainVerifyResponse200 | None:
    """ Verify End-User Portal Domain

     >**Required Scope(s):** account:update

    Limit: 5 per minute for the account (domain verify), as each call makes DNS lookups.

    Checks the claimed domain's DNS records now. When both pass, the domain
    is verified and the end-user portal answers on it. Otherwise the
    response says which record is missing. It answers 404 when no claim is
    waiting to be verified.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostEndUserPortalDomainVerifyResponse200
     """


    return sync_detailed(
        client=client,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostEndUserPortalDomainVerifyResponse200]:
    """ Verify End-User Portal Domain

     >**Required Scope(s):** account:update

    Limit: 5 per minute for the account (domain verify), as each call makes DNS lookups.

    Checks the claimed domain's DNS records now. When both pass, the domain
    is verified and the end-user portal answers on it. Otherwise the
    response says which record is missing. It answers 404 when no claim is
    waiting to be verified.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostEndUserPortalDomainVerifyResponse200]
     """


    kwargs = _get_kwargs(
        brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostEndUserPortalDomainVerifyResponse200 | None:
    """ Verify End-User Portal Domain

     >**Required Scope(s):** account:update

    Limit: 5 per minute for the account (domain verify), as each call makes DNS lookups.

    Checks the claimed domain's DNS records now. When both pass, the domain
    is verified and the end-user portal answers on it. Otherwise the
    response says which record is missing. It answers 404 when no claim is
    waiting to be verified.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostEndUserPortalDomainVerifyResponse200
     """


    return (await asyncio_detailed(
        client=client,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
