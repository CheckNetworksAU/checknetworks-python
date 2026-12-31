from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_compliance_dfv_statement_channel_body import PostComplianceDfvStatementChannelBody
from ...models.post_compliance_dfv_statement_channel_response_201 import PostComplianceDfvStatementChannelResponse201
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    body: PostComplianceDfvStatementChannelBody,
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
        "url": "/compliance/dfv-statement/channels",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostComplianceDfvStatementChannelResponse201 | None:
    if response.status_code == 201:
        response_201 = PostComplianceDfvStatementChannelResponse201.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostComplianceDfvStatementChannelResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostComplianceDfvStatementChannelBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostComplianceDfvStatementChannelResponse201]:
    """ Add Family Violence Support Channel

     >**Required Scope(s):** account:update

    Adds a way for an affected person to reach you, last in order. A web form
    never counts as reaching a person, so `connectsToIndividual` is stored
    false for one. The channels are approved with the wording: on a published
    statement a new one waits, not live, until the change is approved and
    published in the portal. Answers `404` while the end-user portal is off
    on your account.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PostComplianceDfvStatementChannelBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostComplianceDfvStatementChannelResponse201]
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
    body: PostComplianceDfvStatementChannelBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostComplianceDfvStatementChannelResponse201 | None:
    """ Add Family Violence Support Channel

     >**Required Scope(s):** account:update

    Adds a way for an affected person to reach you, last in order. A web form
    never counts as reaching a person, so `connectsToIndividual` is stored
    false for one. The channels are approved with the wording: on a published
    statement a new one waits, not live, until the change is approved and
    published in the portal. Answers `404` while the end-user portal is off
    on your account.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PostComplianceDfvStatementChannelBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostComplianceDfvStatementChannelResponse201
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
    body: PostComplianceDfvStatementChannelBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostComplianceDfvStatementChannelResponse201]:
    """ Add Family Violence Support Channel

     >**Required Scope(s):** account:update

    Adds a way for an affected person to reach you, last in order. A web form
    never counts as reaching a person, so `connectsToIndividual` is stored
    false for one. The channels are approved with the wording: on a published
    statement a new one waits, not live, until the change is approved and
    published in the portal. Answers `404` while the end-user portal is off
    on your account.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PostComplianceDfvStatementChannelBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostComplianceDfvStatementChannelResponse201]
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
    body: PostComplianceDfvStatementChannelBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostComplianceDfvStatementChannelResponse201 | None:
    """ Add Family Violence Support Channel

     >**Required Scope(s):** account:update

    Adds a way for an affected person to reach you, last in order. A web form
    never counts as reaching a person, so `connectsToIndividual` is stored
    false for one. The channels are approved with the wording: on a published
    statement a new one waits, not live, until the change is approved and
    published in the portal. Answers `404` while the end-user portal is off
    on your account.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PostComplianceDfvStatementChannelBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostComplianceDfvStatementChannelResponse201
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
