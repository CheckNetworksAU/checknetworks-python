from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.put_end_user_portal_logo_body import PutEndUserPortalLogoBody
from ...models.put_end_user_portal_logo_response_200 import PutEndUserPortalLogoResponse200
from ...models.put_end_user_portal_logo_variant import check_put_end_user_portal_logo_variant
from ...models.put_end_user_portal_logo_variant import PutEndUserPortalLogoVariant
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    variant: PutEndUserPortalLogoVariant,
    *,
    body: PutEndUserPortalLogoBody,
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
        "url": "/end-user-portal/logos/{variant}".format(variant=quote(str(variant), safe=""),),
        "params": params,
    }

    _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PutEndUserPortalLogoResponse200 | None:
    if response.status_code == 200:
        response_200 = PutEndUserPortalLogoResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PutEndUserPortalLogoResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    variant: PutEndUserPortalLogoVariant,
    *,
    client: AuthenticatedClient,
    body: PutEndUserPortalLogoBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutEndUserPortalLogoResponse200]:
    """ Upload End-User Portal Logo

     >**Required Scope(s):** account:update

    Replace a logo. Send the image as the multipart field `logo`. The light
    logo is PNG or JPEG, because it is also your invoice logo. The dark logo
    and the status page's logos are PNG, JPEG or WebP. We never accept SVG. We read the format from the
    file's content, not its name. The size limit is the portal's, which is
    1 MB unless we have told you otherwise.

    Args:
        variant (PutEndUserPortalLogoVariant):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutEndUserPortalLogoBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutEndUserPortalLogoResponse200]
     """


    kwargs = _get_kwargs(
        variant=variant,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    variant: PutEndUserPortalLogoVariant,
    *,
    client: AuthenticatedClient,
    body: PutEndUserPortalLogoBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutEndUserPortalLogoResponse200 | None:
    """ Upload End-User Portal Logo

     >**Required Scope(s):** account:update

    Replace a logo. Send the image as the multipart field `logo`. The light
    logo is PNG or JPEG, because it is also your invoice logo. The dark logo
    and the status page's logos are PNG, JPEG or WebP. We never accept SVG. We read the format from the
    file's content, not its name. The size limit is the portal's, which is
    1 MB unless we have told you otherwise.

    Args:
        variant (PutEndUserPortalLogoVariant):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutEndUserPortalLogoBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutEndUserPortalLogoResponse200
     """


    return sync_detailed(
        variant=variant,
client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    variant: PutEndUserPortalLogoVariant,
    *,
    client: AuthenticatedClient,
    body: PutEndUserPortalLogoBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutEndUserPortalLogoResponse200]:
    """ Upload End-User Portal Logo

     >**Required Scope(s):** account:update

    Replace a logo. Send the image as the multipart field `logo`. The light
    logo is PNG or JPEG, because it is also your invoice logo. The dark logo
    and the status page's logos are PNG, JPEG or WebP. We never accept SVG. We read the format from the
    file's content, not its name. The size limit is the portal's, which is
    1 MB unless we have told you otherwise.

    Args:
        variant (PutEndUserPortalLogoVariant):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutEndUserPortalLogoBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutEndUserPortalLogoResponse200]
     """


    kwargs = _get_kwargs(
        variant=variant,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    variant: PutEndUserPortalLogoVariant,
    *,
    client: AuthenticatedClient,
    body: PutEndUserPortalLogoBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutEndUserPortalLogoResponse200 | None:
    """ Upload End-User Portal Logo

     >**Required Scope(s):** account:update

    Replace a logo. Send the image as the multipart field `logo`. The light
    logo is PNG or JPEG, because it is also your invoice logo. The dark logo
    and the status page's logos are PNG, JPEG or WebP. We never accept SVG. We read the format from the
    file's content, not its name. The size limit is the portal's, which is
    1 MB unless we have told you otherwise.

    Args:
        variant (PutEndUserPortalLogoVariant):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutEndUserPortalLogoBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutEndUserPortalLogoResponse200
     """


    return (await asyncio_detailed(
        variant=variant,
client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
