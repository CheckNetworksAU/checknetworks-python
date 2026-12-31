from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.put_end_user_portal_icon_body import PutEndUserPortalIconBody
from ...models.put_end_user_portal_icon_response_200 import PutEndUserPortalIconResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    body: PutEndUserPortalIconBody,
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
        "method": "put",
        "url": "/end-user-portal/icon",
        "params": params,
    }

    _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PutEndUserPortalIconResponse200 | None:
    if response.status_code == 200:
        response_200 = PutEndUserPortalIconResponse200.from_dict(response.json())



        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PutEndUserPortalIconResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PutEndUserPortalIconBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutEndUserPortalIconResponse200]:
    """ Upload End-User Portal Icon

     >**Required Scope(s):** account:update

    Replace the icon your end users see in their browser tab and on a
    phone's home screen. Send the image as the multipart field `icon`. It is
    a square PNG, at least 180 by 180 pixels and up to 512 KB. We never
    accept SVG. We read the format from the file's content, not its name.
    With no icon set, the portal shows a plain neutral icon.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutEndUserPortalIconBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutEndUserPortalIconResponse200]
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
    body: PutEndUserPortalIconBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutEndUserPortalIconResponse200 | None:
    """ Upload End-User Portal Icon

     >**Required Scope(s):** account:update

    Replace the icon your end users see in their browser tab and on a
    phone's home screen. Send the image as the multipart field `icon`. It is
    a square PNG, at least 180 by 180 pixels and up to 512 KB. We never
    accept SVG. We read the format from the file's content, not its name.
    With no icon set, the portal shows a plain neutral icon.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutEndUserPortalIconBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutEndUserPortalIconResponse200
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
    body: PutEndUserPortalIconBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutEndUserPortalIconResponse200]:
    """ Upload End-User Portal Icon

     >**Required Scope(s):** account:update

    Replace the icon your end users see in their browser tab and on a
    phone's home screen. Send the image as the multipart field `icon`. It is
    a square PNG, at least 180 by 180 pixels and up to 512 KB. We never
    accept SVG. We read the format from the file's content, not its name.
    With no icon set, the portal shows a plain neutral icon.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutEndUserPortalIconBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutEndUserPortalIconResponse200]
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
    body: PutEndUserPortalIconBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutEndUserPortalIconResponse200 | None:
    """ Upload End-User Portal Icon

     >**Required Scope(s):** account:update

    Replace the icon your end users see in their browser tab and on a
    phone's home screen. Send the image as the multipart field `icon`. It is
    a square PNG, at least 180 by 180 pixels and up to 512 KB. We never
    accept SVG. We read the format from the file's content, not its name.
    With no icon set, the portal shows a plain neutral icon.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutEndUserPortalIconBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutEndUserPortalIconResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
