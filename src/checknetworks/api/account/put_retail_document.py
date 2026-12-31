from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.published_document_kind import check_published_document_kind
from ...models.published_document_kind import PublishedDocumentKind
from ...models.put_retail_document_body import PutRetailDocumentBody
from ...models.put_retail_document_response_200 import PutRetailDocumentResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    kind: PublishedDocumentKind,
    *,
    body: PutRetailDocumentBody,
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
        "url": "/retail/documents/{kind}".format(kind=quote(str(kind), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PutRetailDocumentResponse200 | None:
    if response.status_code == 200:
        response_200 = PutRetailDocumentResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PutRetailDocumentResponse200]:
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
    body: PutRetailDocumentBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutRetailDocumentResponse200]:
    """ Update a Published Document's Draft

     >**Required Scope(s):** account:update

    Saves the draft. Send `sections` to use text, or `url` to link to a page
    on your website; to use your own PDF, upload it to
    `/retail/documents/{kind}/file`. Your end users see nothing new until a
    named person approves and publishes it in the portal, at `portalUrl`.

    `sections` replaces all of them, in the order sent. Keep a section's
    `key` so its guidance stays with it, and leave `key` out of one of your
    own. A `required` section can be reworded, not removed.

    For a kind with `takesNames`, send `documentId` to change a document, or
    leave it out and send `name` to start a new one.

    Args:
        kind (PublishedDocumentKind): A kind of document you publish to your end users. It is also
            the page's
            address on your portal's domain: `/info/support`.
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutRetailDocumentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutRetailDocumentResponse200]
     """


    kwargs = _get_kwargs(
        kind=kind,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    kind: PublishedDocumentKind,
    *,
    client: AuthenticatedClient,
    body: PutRetailDocumentBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutRetailDocumentResponse200 | None:
    """ Update a Published Document's Draft

     >**Required Scope(s):** account:update

    Saves the draft. Send `sections` to use text, or `url` to link to a page
    on your website; to use your own PDF, upload it to
    `/retail/documents/{kind}/file`. Your end users see nothing new until a
    named person approves and publishes it in the portal, at `portalUrl`.

    `sections` replaces all of them, in the order sent. Keep a section's
    `key` so its guidance stays with it, and leave `key` out of one of your
    own. A `required` section can be reworded, not removed.

    For a kind with `takesNames`, send `documentId` to change a document, or
    leave it out and send `name` to start a new one.

    Args:
        kind (PublishedDocumentKind): A kind of document you publish to your end users. It is also
            the page's
            address on your portal's domain: `/info/support`.
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutRetailDocumentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutRetailDocumentResponse200
     """


    return sync_detailed(
        kind=kind,
client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    kind: PublishedDocumentKind,
    *,
    client: AuthenticatedClient,
    body: PutRetailDocumentBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutRetailDocumentResponse200]:
    """ Update a Published Document's Draft

     >**Required Scope(s):** account:update

    Saves the draft. Send `sections` to use text, or `url` to link to a page
    on your website; to use your own PDF, upload it to
    `/retail/documents/{kind}/file`. Your end users see nothing new until a
    named person approves and publishes it in the portal, at `portalUrl`.

    `sections` replaces all of them, in the order sent. Keep a section's
    `key` so its guidance stays with it, and leave `key` out of one of your
    own. A `required` section can be reworded, not removed.

    For a kind with `takesNames`, send `documentId` to change a document, or
    leave it out and send `name` to start a new one.

    Args:
        kind (PublishedDocumentKind): A kind of document you publish to your end users. It is also
            the page's
            address on your portal's domain: `/info/support`.
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutRetailDocumentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutRetailDocumentResponse200]
     """


    kwargs = _get_kwargs(
        kind=kind,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    kind: PublishedDocumentKind,
    *,
    client: AuthenticatedClient,
    body: PutRetailDocumentBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutRetailDocumentResponse200 | None:
    """ Update a Published Document's Draft

     >**Required Scope(s):** account:update

    Saves the draft. Send `sections` to use text, or `url` to link to a page
    on your website; to use your own PDF, upload it to
    `/retail/documents/{kind}/file`. Your end users see nothing new until a
    named person approves and publishes it in the portal, at `portalUrl`.

    `sections` replaces all of them, in the order sent. Keep a section's
    `key` so its guidance stays with it, and leave `key` out of one of your
    own. A `required` section can be reworded, not removed.

    For a kind with `takesNames`, send `documentId` to change a document, or
    leave it out and send `name` to start a new one.

    Args:
        kind (PublishedDocumentKind): A kind of document you publish to your end users. It is also
            the page's
            address on your portal's domain: `/info/support`.
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutRetailDocumentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutRetailDocumentResponse200
     """


    return (await asyncio_detailed(
        kind=kind,
client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
