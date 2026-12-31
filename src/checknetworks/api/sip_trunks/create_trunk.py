from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_trunk_body import CreateTrunkBody
from ...models.create_trunk_response_201 import CreateTrunkResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateTrunkBody,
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
        "url": "/trunks",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateTrunkResponse201 | Error | None:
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateTrunkResponse201 | Error]:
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
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateTrunkResponse201 | Error]:
    """ Create SIP Trunk

     >**Required Scope(s):** voice:create

    Creates a new SIP trunk on your account.

    We assign the SIP domain, username and password. We create the trunk on
    the shared wholesale SIP domain and return the generated credentials in
    the response. The password is revealed **only once**, in the `201`
    response. Store it securely.

    With `bundleId`, we check the trunk the same way and it joins that bundle
    as a draft instead. See `POST /bundles`. We set it up when the bundle is
    submitted. The answer is the bundle item, with the bundle at `Location`.
    Order numbers onto it in the same bundle, with the item's `id` as
    `trunk`. Once it is set up, its `href` reads it. Take its password with
    `POST /trunks/{username}/credential/rotate`.

    A description, recording, number formats and calling limits are set on
    the trunk after it is set up. So a request in a bundle that sends them is
    a 422.

    `externalRef` and `metadata` are taken now and held for the trunk. A
    reference another trunk holds is a 422 now. So is one another open order
    holds for its trunk. If another trunk takes the reference before the
    bundle sets this one up, we leave it off this trunk. The reason is in the
    bundle item's `outcomeReason`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateTrunkBody): `sipUsername`, `sipDomain`, `cpsLimit` and `faxEnabled` are set by
            Check Networks; a request that sends any of them is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateTrunkResponse201 | Error]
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
    body: CreateTrunkBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateTrunkResponse201 | Error | None:
    """ Create SIP Trunk

     >**Required Scope(s):** voice:create

    Creates a new SIP trunk on your account.

    We assign the SIP domain, username and password. We create the trunk on
    the shared wholesale SIP domain and return the generated credentials in
    the response. The password is revealed **only once**, in the `201`
    response. Store it securely.

    With `bundleId`, we check the trunk the same way and it joins that bundle
    as a draft instead. See `POST /bundles`. We set it up when the bundle is
    submitted. The answer is the bundle item, with the bundle at `Location`.
    Order numbers onto it in the same bundle, with the item's `id` as
    `trunk`. Once it is set up, its `href` reads it. Take its password with
    `POST /trunks/{username}/credential/rotate`.

    A description, recording, number formats and calling limits are set on
    the trunk after it is set up. So a request in a bundle that sends them is
    a 422.

    `externalRef` and `metadata` are taken now and held for the trunk. A
    reference another trunk holds is a 422 now. So is one another open order
    holds for its trunk. If another trunk takes the reference before the
    bundle sets this one up, we leave it off this trunk. The reason is in the
    bundle item's `outcomeReason`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateTrunkBody): `sipUsername`, `sipDomain`, `cpsLimit` and `faxEnabled` are set by
            Check Networks; a request that sends any of them is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateTrunkResponse201 | Error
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
    body: CreateTrunkBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateTrunkResponse201 | Error]:
    """ Create SIP Trunk

     >**Required Scope(s):** voice:create

    Creates a new SIP trunk on your account.

    We assign the SIP domain, username and password. We create the trunk on
    the shared wholesale SIP domain and return the generated credentials in
    the response. The password is revealed **only once**, in the `201`
    response. Store it securely.

    With `bundleId`, we check the trunk the same way and it joins that bundle
    as a draft instead. See `POST /bundles`. We set it up when the bundle is
    submitted. The answer is the bundle item, with the bundle at `Location`.
    Order numbers onto it in the same bundle, with the item's `id` as
    `trunk`. Once it is set up, its `href` reads it. Take its password with
    `POST /trunks/{username}/credential/rotate`.

    A description, recording, number formats and calling limits are set on
    the trunk after it is set up. So a request in a bundle that sends them is
    a 422.

    `externalRef` and `metadata` are taken now and held for the trunk. A
    reference another trunk holds is a 422 now. So is one another open order
    holds for its trunk. If another trunk takes the reference before the
    bundle sets this one up, we leave it off this trunk. The reason is in the
    bundle item's `outcomeReason`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateTrunkBody): `sipUsername`, `sipDomain`, `cpsLimit` and `faxEnabled` are set by
            Check Networks; a request that sends any of them is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateTrunkResponse201 | Error]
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
    body: CreateTrunkBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateTrunkResponse201 | Error | None:
    """ Create SIP Trunk

     >**Required Scope(s):** voice:create

    Creates a new SIP trunk on your account.

    We assign the SIP domain, username and password. We create the trunk on
    the shared wholesale SIP domain and return the generated credentials in
    the response. The password is revealed **only once**, in the `201`
    response. Store it securely.

    With `bundleId`, we check the trunk the same way and it joins that bundle
    as a draft instead. See `POST /bundles`. We set it up when the bundle is
    submitted. The answer is the bundle item, with the bundle at `Location`.
    Order numbers onto it in the same bundle, with the item's `id` as
    `trunk`. Once it is set up, its `href` reads it. Take its password with
    `POST /trunks/{username}/credential/rotate`.

    A description, recording, number formats and calling limits are set on
    the trunk after it is set up. So a request in a bundle that sends them is
    a 422.

    `externalRef` and `metadata` are taken now and held for the trunk. A
    reference another trunk holds is a 422 now. So is one another open order
    holds for its trunk. If another trunk takes the reference before the
    bundle sets this one up, we leave it off this trunk. The reason is in the
    bundle item's `outcomeReason`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateTrunkBody): `sipUsername`, `sipDomain`, `cpsLimit` and `faxEnabled` are set by
            Check Networks; a request that sends any of them is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateTrunkResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
