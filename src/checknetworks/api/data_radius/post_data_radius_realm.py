from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_data_radius_realm_body import PostDataRadiusRealmBody
from ...models.post_data_radius_realm_response_202 import PostDataRadiusRealmResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PostDataRadiusRealmBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/radius/realms",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PostDataRadiusRealmResponse202 | None:
    if response.status_code == 202:
        response_202 = PostDataRadiusRealmResponse202.from_dict(response.json())



        return response_202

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PostDataRadiusRealmResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostDataRadiusRealmBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataRadiusRealmResponse202]:
    """ Request a Realm

     Request a PPPoE realm for your account.

    Every PPPoE username is namespaced into your realm, so a realm is
    globally unique and effectively permanent once services are built on it.
    Requests are reviewed by Check Networks rather than granted immediately,
    and PPPoE services cannot be provisioned until yours is in place.

    Use a domain you control.

    Args:
        idempotency_key (str | Unset):
        body (PostDataRadiusRealmBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataRadiusRealmResponse202]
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
    body: PostDataRadiusRealmBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataRadiusRealmResponse202 | None:
    """ Request a Realm

     Request a PPPoE realm for your account.

    Every PPPoE username is namespaced into your realm, so a realm is
    globally unique and effectively permanent once services are built on it.
    Requests are reviewed by Check Networks rather than granted immediately,
    and PPPoE services cannot be provisioned until yours is in place.

    Use a domain you control.

    Args:
        idempotency_key (str | Unset):
        body (PostDataRadiusRealmBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataRadiusRealmResponse202
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostDataRadiusRealmBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataRadiusRealmResponse202]:
    """ Request a Realm

     Request a PPPoE realm for your account.

    Every PPPoE username is namespaced into your realm, so a realm is
    globally unique and effectively permanent once services are built on it.
    Requests are reviewed by Check Networks rather than granted immediately,
    and PPPoE services cannot be provisioned until yours is in place.

    Use a domain you control.

    Args:
        idempotency_key (str | Unset):
        body (PostDataRadiusRealmBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataRadiusRealmResponse202]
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
    body: PostDataRadiusRealmBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataRadiusRealmResponse202 | None:
    """ Request a Realm

     Request a PPPoE realm for your account.

    Every PPPoE username is namespaced into your realm, so a realm is
    globally unique and effectively permanent once services are built on it.
    Requests are reviewed by Check Networks rather than granted immediately,
    and PPPoE services cannot be provisioned until yours is in place.

    Use a domain you control.

    Args:
        idempotency_key (str | Unset):
        body (PostDataRadiusRealmBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataRadiusRealmResponse202
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
