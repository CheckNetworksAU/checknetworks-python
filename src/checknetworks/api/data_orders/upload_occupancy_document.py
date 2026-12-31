from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.upload_occupancy_document_body import UploadOccupancyDocumentBody
from ...models.upload_occupancy_document_response_201 import UploadOccupancyDocumentResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: UploadOccupancyDocumentBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/occupancy-documents",
    }

    _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UploadOccupancyDocumentResponse201 | None:
    if response.status_code == 201:
        response_201 = UploadOccupancyDocumentResponse201.from_dict(response.json())



        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UploadOccupancyDocumentResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: UploadOccupancyDocumentBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UploadOccupancyDocumentResponse201]:
    """ Upload a proof of occupancy

     >**Required Scope(s):** data:create

    Use this when the end user has moved into premises whose line or port is
    still in use by someone else, and you can't give the old service's id.
    Order a Connect Outstanding with a proof of occupancy instead.

    Say which proof it is as `documentType`. Only these are accepted. Three
    stand alone:

    - `lease`: a lease.
    - `rentalAgreement`: a rental agreement.
    - `contractOfSale`: a contract of sale.

    The others are pairs, and need both documents. Send the first as `file`
    and the second as `supportingFile`:

    - `occupantDeclarationUtilityBill`: the new occupant's statutory
      declaration, with a utility bill (rates, power or water).
    - `ownerDeclarationRentReceipt`: the property owner's statutory
      declaration, with a rent receipt.
    - `ownerDeclarationBondReceipt`: the property owner's statutory
      declaration, with a bond payment receipt.
    - `agentDocumentRentReceipt`: real estate agent documentation, with a
      rent receipt.
    - `agentDocumentBondReceipt`: real estate agent documentation, with a
      bond payment receipt.

    Send `multipart/form-data`. Each document must be a PDF, JPEG or PNG up
    to 10 MB. `occupancyDate` is the date it says occupancy starts, and
    `nameOnDocument` the name it is in. The service can't be connected before
    `occupancyDate`: an earlier order is a `422`.

    Put the answer's `id` on the order as `occupancyDocumentId`, with
    `occupancyConfirmed` true, on `POST /data/orders` or the NBN Connect
    routes. Each proof is used by one order. We keep it with the order as
    evidence, for as long as we keep the order record. We store it privately
    against your account and never serve it to anyone outside it.

    We pass the document on to the carrier, so every upload is
    virus-scanned. A file of another type or over 10 MB is a `422`, and so
    is one that fails the scan, or any upload while our scanner can't be
    reached: send it again in a few minutes.

    Args:
        idempotency_key (str | Unset):
        body (UploadOccupancyDocumentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UploadOccupancyDocumentResponse201]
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
    body: UploadOccupancyDocumentBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UploadOccupancyDocumentResponse201 | None:
    """ Upload a proof of occupancy

     >**Required Scope(s):** data:create

    Use this when the end user has moved into premises whose line or port is
    still in use by someone else, and you can't give the old service's id.
    Order a Connect Outstanding with a proof of occupancy instead.

    Say which proof it is as `documentType`. Only these are accepted. Three
    stand alone:

    - `lease`: a lease.
    - `rentalAgreement`: a rental agreement.
    - `contractOfSale`: a contract of sale.

    The others are pairs, and need both documents. Send the first as `file`
    and the second as `supportingFile`:

    - `occupantDeclarationUtilityBill`: the new occupant's statutory
      declaration, with a utility bill (rates, power or water).
    - `ownerDeclarationRentReceipt`: the property owner's statutory
      declaration, with a rent receipt.
    - `ownerDeclarationBondReceipt`: the property owner's statutory
      declaration, with a bond payment receipt.
    - `agentDocumentRentReceipt`: real estate agent documentation, with a
      rent receipt.
    - `agentDocumentBondReceipt`: real estate agent documentation, with a
      bond payment receipt.

    Send `multipart/form-data`. Each document must be a PDF, JPEG or PNG up
    to 10 MB. `occupancyDate` is the date it says occupancy starts, and
    `nameOnDocument` the name it is in. The service can't be connected before
    `occupancyDate`: an earlier order is a `422`.

    Put the answer's `id` on the order as `occupancyDocumentId`, with
    `occupancyConfirmed` true, on `POST /data/orders` or the NBN Connect
    routes. Each proof is used by one order. We keep it with the order as
    evidence, for as long as we keep the order record. We store it privately
    against your account and never serve it to anyone outside it.

    We pass the document on to the carrier, so every upload is
    virus-scanned. A file of another type or over 10 MB is a `422`, and so
    is one that fails the scan, or any upload while our scanner can't be
    reached: send it again in a few minutes.

    Args:
        idempotency_key (str | Unset):
        body (UploadOccupancyDocumentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UploadOccupancyDocumentResponse201
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: UploadOccupancyDocumentBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UploadOccupancyDocumentResponse201]:
    """ Upload a proof of occupancy

     >**Required Scope(s):** data:create

    Use this when the end user has moved into premises whose line or port is
    still in use by someone else, and you can't give the old service's id.
    Order a Connect Outstanding with a proof of occupancy instead.

    Say which proof it is as `documentType`. Only these are accepted. Three
    stand alone:

    - `lease`: a lease.
    - `rentalAgreement`: a rental agreement.
    - `contractOfSale`: a contract of sale.

    The others are pairs, and need both documents. Send the first as `file`
    and the second as `supportingFile`:

    - `occupantDeclarationUtilityBill`: the new occupant's statutory
      declaration, with a utility bill (rates, power or water).
    - `ownerDeclarationRentReceipt`: the property owner's statutory
      declaration, with a rent receipt.
    - `ownerDeclarationBondReceipt`: the property owner's statutory
      declaration, with a bond payment receipt.
    - `agentDocumentRentReceipt`: real estate agent documentation, with a
      rent receipt.
    - `agentDocumentBondReceipt`: real estate agent documentation, with a
      bond payment receipt.

    Send `multipart/form-data`. Each document must be a PDF, JPEG or PNG up
    to 10 MB. `occupancyDate` is the date it says occupancy starts, and
    `nameOnDocument` the name it is in. The service can't be connected before
    `occupancyDate`: an earlier order is a `422`.

    Put the answer's `id` on the order as `occupancyDocumentId`, with
    `occupancyConfirmed` true, on `POST /data/orders` or the NBN Connect
    routes. Each proof is used by one order. We keep it with the order as
    evidence, for as long as we keep the order record. We store it privately
    against your account and never serve it to anyone outside it.

    We pass the document on to the carrier, so every upload is
    virus-scanned. A file of another type or over 10 MB is a `422`, and so
    is one that fails the scan, or any upload while our scanner can't be
    reached: send it again in a few minutes.

    Args:
        idempotency_key (str | Unset):
        body (UploadOccupancyDocumentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UploadOccupancyDocumentResponse201]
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
    body: UploadOccupancyDocumentBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UploadOccupancyDocumentResponse201 | None:
    """ Upload a proof of occupancy

     >**Required Scope(s):** data:create

    Use this when the end user has moved into premises whose line or port is
    still in use by someone else, and you can't give the old service's id.
    Order a Connect Outstanding with a proof of occupancy instead.

    Say which proof it is as `documentType`. Only these are accepted. Three
    stand alone:

    - `lease`: a lease.
    - `rentalAgreement`: a rental agreement.
    - `contractOfSale`: a contract of sale.

    The others are pairs, and need both documents. Send the first as `file`
    and the second as `supportingFile`:

    - `occupantDeclarationUtilityBill`: the new occupant's statutory
      declaration, with a utility bill (rates, power or water).
    - `ownerDeclarationRentReceipt`: the property owner's statutory
      declaration, with a rent receipt.
    - `ownerDeclarationBondReceipt`: the property owner's statutory
      declaration, with a bond payment receipt.
    - `agentDocumentRentReceipt`: real estate agent documentation, with a
      rent receipt.
    - `agentDocumentBondReceipt`: real estate agent documentation, with a
      bond payment receipt.

    Send `multipart/form-data`. Each document must be a PDF, JPEG or PNG up
    to 10 MB. `occupancyDate` is the date it says occupancy starts, and
    `nameOnDocument` the name it is in. The service can't be connected before
    `occupancyDate`: an earlier order is a `422`.

    Put the answer's `id` on the order as `occupancyDocumentId`, with
    `occupancyConfirmed` true, on `POST /data/orders` or the NBN Connect
    routes. Each proof is used by one order. We keep it with the order as
    evidence, for as long as we keep the order record. We store it privately
    against your account and never serve it to anyone outside it.

    We pass the document on to the carrier, so every upload is
    virus-scanned. A file of another type or over 10 MB is a `422`, and so
    is one that fails the scan, or any upload while our scanner can't be
    reached: send it again in a few minutes.

    Args:
        idempotency_key (str | Unset):
        body (UploadOccupancyDocumentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UploadOccupancyDocumentResponse201
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
