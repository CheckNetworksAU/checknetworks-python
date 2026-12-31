from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_bundle_body import CreateBundleBody
from ...models.create_bundle_response_201 import CreateBundleResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateBundleBody | Unset = UNSET,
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
        "url": "/bundles",
        "params": params,
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateBundleResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateBundleResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateBundleResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateBundleBody | Unset = UNSET,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateBundleResponse201 | Error]:
    """ Start a bundle

     >**Required Scope(s):** data:create

    Starts an empty bundle, as the portal's Start a bundle does. Add to it
    through each item's own order route, with the bundle's id. Send
    `bundleId` on `POST /data/orders` and `POST /trunks`, and `bundle` on
    `POST /numbers`. Each joins as a draft. Nothing is sent until you submit
    the bundle with `POST /bundles/{id}/submit`.

    Numbers and a trunk added after a data order start once the items above
    them have completed. Nothing then rings or bills before the service it
    runs over. Change that, and the order, with
    `PATCH /bundles/{id}/items/{itemId}`.

    A bundle is submitted as a data order. An account that may not order
    data services is refused with `403` here, before anything is added.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateBundleBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateBundleResponse201 | Error]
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
    body: CreateBundleBody | Unset = UNSET,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateBundleResponse201 | Error | None:
    """ Start a bundle

     >**Required Scope(s):** data:create

    Starts an empty bundle, as the portal's Start a bundle does. Add to it
    through each item's own order route, with the bundle's id. Send
    `bundleId` on `POST /data/orders` and `POST /trunks`, and `bundle` on
    `POST /numbers`. Each joins as a draft. Nothing is sent until you submit
    the bundle with `POST /bundles/{id}/submit`.

    Numbers and a trunk added after a data order start once the items above
    them have completed. Nothing then rings or bills before the service it
    runs over. Change that, and the order, with
    `PATCH /bundles/{id}/items/{itemId}`.

    A bundle is submitted as a data order. An account that may not order
    data services is refused with `403` here, before anything is added.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateBundleBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateBundleResponse201 | Error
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
    body: CreateBundleBody | Unset = UNSET,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateBundleResponse201 | Error]:
    """ Start a bundle

     >**Required Scope(s):** data:create

    Starts an empty bundle, as the portal's Start a bundle does. Add to it
    through each item's own order route, with the bundle's id. Send
    `bundleId` on `POST /data/orders` and `POST /trunks`, and `bundle` on
    `POST /numbers`. Each joins as a draft. Nothing is sent until you submit
    the bundle with `POST /bundles/{id}/submit`.

    Numbers and a trunk added after a data order start once the items above
    them have completed. Nothing then rings or bills before the service it
    runs over. Change that, and the order, with
    `PATCH /bundles/{id}/items/{itemId}`.

    A bundle is submitted as a data order. An account that may not order
    data services is refused with `403` here, before anything is added.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateBundleBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateBundleResponse201 | Error]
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
    body: CreateBundleBody | Unset = UNSET,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateBundleResponse201 | Error | None:
    """ Start a bundle

     >**Required Scope(s):** data:create

    Starts an empty bundle, as the portal's Start a bundle does. Add to it
    through each item's own order route, with the bundle's id. Send
    `bundleId` on `POST /data/orders` and `POST /trunks`, and `bundle` on
    `POST /numbers`. Each joins as a draft. Nothing is sent until you submit
    the bundle with `POST /bundles/{id}/submit`.

    Numbers and a trunk added after a data order start once the items above
    them have completed. Nothing then rings or bills before the service it
    runs over. Change that, and the order, with
    `PATCH /bundles/{id}/items/{itemId}`.

    A bundle is submitted as a data order. An account that may not order
    data services is refused with `403` here, before anything is added.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateBundleBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateBundleResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
