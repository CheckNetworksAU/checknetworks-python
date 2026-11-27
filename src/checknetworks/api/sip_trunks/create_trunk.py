from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_trunk_body import CreateTrunkBody
from ...models.create_trunk_response_201 import CreateTrunkResponse201
from ...models.error import Error
from typing import cast



def _get_kwargs(
    *,
    body: CreateTrunkBody,
    idempotency_key: str,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/trunks",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CreateTrunkResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateTrunkResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CreateTrunkResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateTrunkBody,
    idempotency_key: str,

) -> Response[CreateTrunkResponse201 | Error]:
    """ Create SIP Trunk

     >**Required Scope(s):** voice:create

    Create a new SIP trunk on your account.

    The SIP domain, username and password are platform-assigned: the trunk
    is created on the shared wholesale SIP domain and the generated
    credentials are returned in the response. The password is revealed
    **only once**, in the `201` response — store it securely.

    With `bundleId`, the trunk is checked the same way and joins that bundle
    as a draft instead (see `POST /bundles`): it is set up when the bundle is
    submitted, and the answer is the bundle item, with the bundle at
    `Location`. Order numbers onto it in the same bundle with the item's `id`
    as `trunk`. Once it is set up, its `href` reads it; take its password with
    `POST /trunks/{username}/credential/rotate`. A description, recording,
    number formats and calling limits are set on the trunk then, so a request
    in a bundle that sends them is a 422. `externalRef` and `metadata` are
    taken now and held for the trunk: a reference another trunk holds, or one
    another open order holds for its trunk, is a 422 now, and one another
    trunk takes before the bundle sets this one up is left off it, with the
    reason in the bundle item's `outcomeReason`.

    Args:
        idempotency_key (str):
        body (CreateTrunkBody): `sipUsername`, `sipDomain`, `cpsLimit` and `faxEnabled` are set by
            Check Networks; a request that sends any of them is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateTrunkResponse201 | Error]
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
    body: CreateTrunkBody,
    idempotency_key: str,

) -> CreateTrunkResponse201 | Error | None:
    """ Create SIP Trunk

     >**Required Scope(s):** voice:create

    Create a new SIP trunk on your account.

    The SIP domain, username and password are platform-assigned: the trunk
    is created on the shared wholesale SIP domain and the generated
    credentials are returned in the response. The password is revealed
    **only once**, in the `201` response — store it securely.

    With `bundleId`, the trunk is checked the same way and joins that bundle
    as a draft instead (see `POST /bundles`): it is set up when the bundle is
    submitted, and the answer is the bundle item, with the bundle at
    `Location`. Order numbers onto it in the same bundle with the item's `id`
    as `trunk`. Once it is set up, its `href` reads it; take its password with
    `POST /trunks/{username}/credential/rotate`. A description, recording,
    number formats and calling limits are set on the trunk then, so a request
    in a bundle that sends them is a 422. `externalRef` and `metadata` are
    taken now and held for the trunk: a reference another trunk holds, or one
    another open order holds for its trunk, is a 422 now, and one another
    trunk takes before the bundle sets this one up is left off it, with the
    reason in the bundle item's `outcomeReason`.

    Args:
        idempotency_key (str):
        body (CreateTrunkBody): `sipUsername`, `sipDomain`, `cpsLimit` and `faxEnabled` are set by
            Check Networks; a request that sends any of them is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateTrunkResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateTrunkBody,
    idempotency_key: str,

) -> Response[CreateTrunkResponse201 | Error]:
    """ Create SIP Trunk

     >**Required Scope(s):** voice:create

    Create a new SIP trunk on your account.

    The SIP domain, username and password are platform-assigned: the trunk
    is created on the shared wholesale SIP domain and the generated
    credentials are returned in the response. The password is revealed
    **only once**, in the `201` response — store it securely.

    With `bundleId`, the trunk is checked the same way and joins that bundle
    as a draft instead (see `POST /bundles`): it is set up when the bundle is
    submitted, and the answer is the bundle item, with the bundle at
    `Location`. Order numbers onto it in the same bundle with the item's `id`
    as `trunk`. Once it is set up, its `href` reads it; take its password with
    `POST /trunks/{username}/credential/rotate`. A description, recording,
    number formats and calling limits are set on the trunk then, so a request
    in a bundle that sends them is a 422. `externalRef` and `metadata` are
    taken now and held for the trunk: a reference another trunk holds, or one
    another open order holds for its trunk, is a 422 now, and one another
    trunk takes before the bundle sets this one up is left off it, with the
    reason in the bundle item's `outcomeReason`.

    Args:
        idempotency_key (str):
        body (CreateTrunkBody): `sipUsername`, `sipDomain`, `cpsLimit` and `faxEnabled` are set by
            Check Networks; a request that sends any of them is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateTrunkResponse201 | Error]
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
    body: CreateTrunkBody,
    idempotency_key: str,

) -> CreateTrunkResponse201 | Error | None:
    """ Create SIP Trunk

     >**Required Scope(s):** voice:create

    Create a new SIP trunk on your account.

    The SIP domain, username and password are platform-assigned: the trunk
    is created on the shared wholesale SIP domain and the generated
    credentials are returned in the response. The password is revealed
    **only once**, in the `201` response — store it securely.

    With `bundleId`, the trunk is checked the same way and joins that bundle
    as a draft instead (see `POST /bundles`): it is set up when the bundle is
    submitted, and the answer is the bundle item, with the bundle at
    `Location`. Order numbers onto it in the same bundle with the item's `id`
    as `trunk`. Once it is set up, its `href` reads it; take its password with
    `POST /trunks/{username}/credential/rotate`. A description, recording,
    number formats and calling limits are set on the trunk then, so a request
    in a bundle that sends them is a 422. `externalRef` and `metadata` are
    taken now and held for the trunk: a reference another trunk holds, or one
    another open order holds for its trunk, is a 422 now, and one another
    trunk takes before the bundle sets this one up is left off it, with the
    reason in the bundle item's `outcomeReason`.

    Args:
        idempotency_key (str):
        body (CreateTrunkBody): `sipUsername`, `sipDomain`, `cpsLimit` and `faxEnabled` are set by
            Check Networks; a request that sends any of them is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateTrunkResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
