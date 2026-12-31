from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_retail_document_response_200 import GetRetailDocumentResponse200
from ...models.published_document_kind import check_published_document_kind
from ...models.published_document_kind import PublishedDocumentKind
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    kind: PublishedDocumentKind,
    *,
    brand: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_brand: str | Unset = UNSET
    if not isinstance(brand, Unset):
        json_brand = str(brand)
    params["brand"] = json_brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/retail/documents/{kind}".format(kind=quote(str(kind), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetRetailDocumentResponse200 | None:
    if response.status_code == 200:
        response_200 = GetRetailDocumentResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetRetailDocumentResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    kind: PublishedDocumentKind,
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,

) -> Response[Error | GetRetailDocumentResponse200]:
    """ Get a Published Document

     >**Required Scope(s):** account:read

    Your documents of one kind: each draft, what still stops it being
    published, the version your end users read now, and every version you have
    published. Until you save one, the draft is our text. Answers `404` for a
    kind that does not exist, and while the end-user portal is off on your
    account.

    A version of your terms published by mistake is taken off the public page
    by a named person in the portal, at `portalUrl`. It then shows here with
    the state `taken_down`, when, who and why.

    Args:
        kind (PublishedDocumentKind): A kind of document you publish to your end users. It is also
            the page's
            address on your portal's domain: `/info/support`.
        brand (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetRetailDocumentResponse200]
     """


    kwargs = _get_kwargs(
        kind=kind,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    kind: PublishedDocumentKind,
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,

) -> Error | GetRetailDocumentResponse200 | None:
    """ Get a Published Document

     >**Required Scope(s):** account:read

    Your documents of one kind: each draft, what still stops it being
    published, the version your end users read now, and every version you have
    published. Until you save one, the draft is our text. Answers `404` for a
    kind that does not exist, and while the end-user portal is off on your
    account.

    A version of your terms published by mistake is taken off the public page
    by a named person in the portal, at `portalUrl`. It then shows here with
    the state `taken_down`, when, who and why.

    Args:
        kind (PublishedDocumentKind): A kind of document you publish to your end users. It is also
            the page's
            address on your portal's domain: `/info/support`.
        brand (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetRetailDocumentResponse200
     """


    return sync_detailed(
        kind=kind,
client=client,
brand=brand,

    ).parsed

async def asyncio_detailed(
    kind: PublishedDocumentKind,
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,

) -> Response[Error | GetRetailDocumentResponse200]:
    """ Get a Published Document

     >**Required Scope(s):** account:read

    Your documents of one kind: each draft, what still stops it being
    published, the version your end users read now, and every version you have
    published. Until you save one, the draft is our text. Answers `404` for a
    kind that does not exist, and while the end-user portal is off on your
    account.

    A version of your terms published by mistake is taken off the public page
    by a named person in the portal, at `portalUrl`. It then shows here with
    the state `taken_down`, when, who and why.

    Args:
        kind (PublishedDocumentKind): A kind of document you publish to your end users. It is also
            the page's
            address on your portal's domain: `/info/support`.
        brand (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetRetailDocumentResponse200]
     """


    kwargs = _get_kwargs(
        kind=kind,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    kind: PublishedDocumentKind,
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,

) -> Error | GetRetailDocumentResponse200 | None:
    """ Get a Published Document

     >**Required Scope(s):** account:read

    Your documents of one kind: each draft, what still stops it being
    published, the version your end users read now, and every version you have
    published. Until you save one, the draft is our text. Answers `404` for a
    kind that does not exist, and while the end-user portal is off on your
    account.

    A version of your terms published by mistake is taken off the public page
    by a named person in the portal, at `portalUrl`. It then shows here with
    the state `taken_down`, when, who and why.

    Args:
        kind (PublishedDocumentKind): A kind of document you publish to your end users. It is also
            the page's
            address on your portal's domain: `/info/support`.
        brand (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetRetailDocumentResponse200
     """


    return (await asyncio_detailed(
        kind=kind,
client=client,
brand=brand,

    )).parsed
