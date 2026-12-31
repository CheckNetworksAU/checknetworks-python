from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.patch_end_user_portal_branding_body import PatchEndUserPortalBrandingBody
from ...models.patch_end_user_portal_branding_response_200 import PatchEndUserPortalBrandingResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    body: PatchEndUserPortalBrandingBody,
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
        "method": "patch",
        "url": "/end-user-portal/branding",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PatchEndUserPortalBrandingResponse200 | None:
    if response.status_code == 200:
        response_200 = PatchEndUserPortalBrandingResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PatchEndUserPortalBrandingResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PatchEndUserPortalBrandingBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchEndUserPortalBrandingResponse200]:
    """ Update End-User Portal Branding

     >**Required Scope(s):** account:update

    Send the branding fields you want to change. Only the fields you send
    change, and the portal's rules apply to the result. The display name is
    required, so set it with your first change. We refuse a brand colour
    that has less than 4.5:1 contrast against white, and the error gives
    its ratio. Set logos with `PUT /end-user-portal/logos/{variant}` and the
    icon with `PUT /end-user-portal/icon`. Each change is in your audit log
    under this key's name.

    The `statusPage` fields brand your own status page. They don't need the
    display name. We refuse a `statusPageBrandColor` with less than 4.5:1
    contrast against white, and a `statusPageHeaderColor` whose text reaches
    4.5:1 in neither white nor dark ink, and the error gives the ratios. Set
    the status page's logos with the `status` and `status-dark` variants, and
    its favicon with `PUT /end-user-portal/status-favicon`.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PatchEndUserPortalBrandingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchEndUserPortalBrandingResponse200]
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
    body: PatchEndUserPortalBrandingBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchEndUserPortalBrandingResponse200 | None:
    """ Update End-User Portal Branding

     >**Required Scope(s):** account:update

    Send the branding fields you want to change. Only the fields you send
    change, and the portal's rules apply to the result. The display name is
    required, so set it with your first change. We refuse a brand colour
    that has less than 4.5:1 contrast against white, and the error gives
    its ratio. Set logos with `PUT /end-user-portal/logos/{variant}` and the
    icon with `PUT /end-user-portal/icon`. Each change is in your audit log
    under this key's name.

    The `statusPage` fields brand your own status page. They don't need the
    display name. We refuse a `statusPageBrandColor` with less than 4.5:1
    contrast against white, and a `statusPageHeaderColor` whose text reaches
    4.5:1 in neither white nor dark ink, and the error gives the ratios. Set
    the status page's logos with the `status` and `status-dark` variants, and
    its favicon with `PUT /end-user-portal/status-favicon`.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PatchEndUserPortalBrandingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchEndUserPortalBrandingResponse200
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
    body: PatchEndUserPortalBrandingBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchEndUserPortalBrandingResponse200]:
    """ Update End-User Portal Branding

     >**Required Scope(s):** account:update

    Send the branding fields you want to change. Only the fields you send
    change, and the portal's rules apply to the result. The display name is
    required, so set it with your first change. We refuse a brand colour
    that has less than 4.5:1 contrast against white, and the error gives
    its ratio. Set logos with `PUT /end-user-portal/logos/{variant}` and the
    icon with `PUT /end-user-portal/icon`. Each change is in your audit log
    under this key's name.

    The `statusPage` fields brand your own status page. They don't need the
    display name. We refuse a `statusPageBrandColor` with less than 4.5:1
    contrast against white, and a `statusPageHeaderColor` whose text reaches
    4.5:1 in neither white nor dark ink, and the error gives the ratios. Set
    the status page's logos with the `status` and `status-dark` variants, and
    its favicon with `PUT /end-user-portal/status-favicon`.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PatchEndUserPortalBrandingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchEndUserPortalBrandingResponse200]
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
    body: PatchEndUserPortalBrandingBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchEndUserPortalBrandingResponse200 | None:
    """ Update End-User Portal Branding

     >**Required Scope(s):** account:update

    Send the branding fields you want to change. Only the fields you send
    change, and the portal's rules apply to the result. The display name is
    required, so set it with your first change. We refuse a brand colour
    that has less than 4.5:1 contrast against white, and the error gives
    its ratio. Set logos with `PUT /end-user-portal/logos/{variant}` and the
    icon with `PUT /end-user-portal/icon`. Each change is in your audit log
    under this key's name.

    The `statusPage` fields brand your own status page. They don't need the
    display name. We refuse a `statusPageBrandColor` with less than 4.5:1
    contrast against white, and a `statusPageHeaderColor` whose text reaches
    4.5:1 in neither white nor dark ink, and the error gives the ratios. Set
    the status page's logos with the `status` and `status-dark` variants, and
    its favicon with `PUT /end-user-portal/status-favicon`.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PatchEndUserPortalBrandingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchEndUserPortalBrandingResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
