from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_partner_invite_body import CreatePartnerInviteBody
from ...models.create_partner_invite_response_201 import CreatePartnerInviteResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreatePartnerInviteBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/partners/invites",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreatePartnerInviteResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreatePartnerInviteResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreatePartnerInviteResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreatePartnerInviteBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreatePartnerInviteResponse201 | Error]:
    """ Invite A Partner

     >**Required Scope(s):** account:create

    Emails an invitation to a partner login. Once the partner accepts, they
    see only the end users and products named here. Give them permissions
    afterwards with `PUT /partners/{partnerId}/scope`.

    `endUsers` are end-user numbers on your account. `products` are product
    ids on your retail price book. An unknown one answers `422`. So does an
    email that already has a login on your account, or an open invitation.

    `brands` limits the partner to some of your brands. Leave it out and they
    have every brand. An end user of a brand the partner does not have answers
    `422`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreatePartnerInviteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatePartnerInviteResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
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
    body: CreatePartnerInviteBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreatePartnerInviteResponse201 | Error | None:
    """ Invite A Partner

     >**Required Scope(s):** account:create

    Emails an invitation to a partner login. Once the partner accepts, they
    see only the end users and products named here. Give them permissions
    afterwards with `PUT /partners/{partnerId}/scope`.

    `endUsers` are end-user numbers on your account. `products` are product
    ids on your retail price book. An unknown one answers `422`. So does an
    email that already has a login on your account, or an open invitation.

    `brands` limits the partner to some of your brands. Leave it out and they
    have every brand. An end user of a brand the partner does not have answers
    `422`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreatePartnerInviteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatePartnerInviteResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreatePartnerInviteBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreatePartnerInviteResponse201 | Error]:
    """ Invite A Partner

     >**Required Scope(s):** account:create

    Emails an invitation to a partner login. Once the partner accepts, they
    see only the end users and products named here. Give them permissions
    afterwards with `PUT /partners/{partnerId}/scope`.

    `endUsers` are end-user numbers on your account. `products` are product
    ids on your retail price book. An unknown one answers `422`. So does an
    email that already has a login on your account, or an open invitation.

    `brands` limits the partner to some of your brands. Leave it out and they
    have every brand. An end user of a brand the partner does not have answers
    `422`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreatePartnerInviteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatePartnerInviteResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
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
    body: CreatePartnerInviteBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreatePartnerInviteResponse201 | Error | None:
    """ Invite A Partner

     >**Required Scope(s):** account:create

    Emails an invitation to a partner login. Once the partner accepts, they
    see only the end users and products named here. Give them permissions
    afterwards with `PUT /partners/{partnerId}/scope`.

    `endUsers` are end-user numbers on your account. `products` are product
    ids on your retail price book. An unknown one answers `422`. So does an
    email that already has a login on your account, or an open invitation.

    `brands` limits the partner to some of your brands. Leave it out and they
    have every brand. An end user of a brand the partner does not have answers
    `422`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreatePartnerInviteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatePartnerInviteResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
