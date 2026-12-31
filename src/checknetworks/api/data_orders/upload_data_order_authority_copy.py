from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.upload_data_order_authority_copy_body import UploadDataOrderAuthorityCopyBody
from ...models.upload_data_order_authority_copy_response_200 import UploadDataOrderAuthorityCopyResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    order_id: str,
    *,
    body: UploadDataOrderAuthorityCopyBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/orders/{order_id}/authority-copy".format(order_id=quote(str(order_id), safe=""),),
    }

    _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UploadDataOrderAuthorityCopyResponse200 | None:
    if response.status_code == 200:
        response_200 = UploadDataOrderAuthorityCopyResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UploadDataOrderAuthorityCopyResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: UploadDataOrderAuthorityCopyBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UploadDataOrderAuthorityCopyResponse200]:
    """ Upload the copy of the customer authority

     >**Required Scope(s):** data:update

    Answers a request for a copy of the customer authority. We pass it on to
    the previous provider. They must have it within two business days of
    asking, or the transfer is deemed invalid and can be reversed, so upload
    it well before `dueAt`.

    Send `multipart/form-data` with one PDF, JPEG or PNG up to 10 MB as
    `file`. Another upload replaces the first, until we pass it on. After that
    it is a `409`. An order nobody has asked about is a `404`.

    We keep the copy with the order, privately, for as long as we keep the
    order record.

    Every upload is virus-scanned. A file of another type or over 10 MB is a
    `422`, and so is one that fails the scan, or any upload while our scanner
    can't be reached: send it again in a few minutes.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (UploadDataOrderAuthorityCopyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UploadDataOrderAuthorityCopyResponse200]
     """


    kwargs = _get_kwargs(
        order_id=order_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: UploadDataOrderAuthorityCopyBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UploadDataOrderAuthorityCopyResponse200 | None:
    """ Upload the copy of the customer authority

     >**Required Scope(s):** data:update

    Answers a request for a copy of the customer authority. We pass it on to
    the previous provider. They must have it within two business days of
    asking, or the transfer is deemed invalid and can be reversed, so upload
    it well before `dueAt`.

    Send `multipart/form-data` with one PDF, JPEG or PNG up to 10 MB as
    `file`. Another upload replaces the first, until we pass it on. After that
    it is a `409`. An order nobody has asked about is a `404`.

    We keep the copy with the order, privately, for as long as we keep the
    order record.

    Every upload is virus-scanned. A file of another type or over 10 MB is a
    `422`, and so is one that fails the scan, or any upload while our scanner
    can't be reached: send it again in a few minutes.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (UploadDataOrderAuthorityCopyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UploadDataOrderAuthorityCopyResponse200
     """


    return sync_detailed(
        order_id=order_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: UploadDataOrderAuthorityCopyBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UploadDataOrderAuthorityCopyResponse200]:
    """ Upload the copy of the customer authority

     >**Required Scope(s):** data:update

    Answers a request for a copy of the customer authority. We pass it on to
    the previous provider. They must have it within two business days of
    asking, or the transfer is deemed invalid and can be reversed, so upload
    it well before `dueAt`.

    Send `multipart/form-data` with one PDF, JPEG or PNG up to 10 MB as
    `file`. Another upload replaces the first, until we pass it on. After that
    it is a `409`. An order nobody has asked about is a `404`.

    We keep the copy with the order, privately, for as long as we keep the
    order record.

    Every upload is virus-scanned. A file of another type or over 10 MB is a
    `422`, and so is one that fails the scan, or any upload while our scanner
    can't be reached: send it again in a few minutes.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (UploadDataOrderAuthorityCopyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UploadDataOrderAuthorityCopyResponse200]
     """


    kwargs = _get_kwargs(
        order_id=order_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: UploadDataOrderAuthorityCopyBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UploadDataOrderAuthorityCopyResponse200 | None:
    """ Upload the copy of the customer authority

     >**Required Scope(s):** data:update

    Answers a request for a copy of the customer authority. We pass it on to
    the previous provider. They must have it within two business days of
    asking, or the transfer is deemed invalid and can be reversed, so upload
    it well before `dueAt`.

    Send `multipart/form-data` with one PDF, JPEG or PNG up to 10 MB as
    `file`. Another upload replaces the first, until we pass it on. After that
    it is a `409`. An order nobody has asked about is a `404`.

    We keep the copy with the order, privately, for as long as we keep the
    order record.

    Every upload is virus-scanned. A file of another type or over 10 MB is a
    `422`, and so is one that fails the scan, or any upload while our scanner
    can't be reached: send it again in a few minutes.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (UploadDataOrderAuthorityCopyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UploadDataOrderAuthorityCopyResponse200
     """


    return (await asyncio_detailed(
        order_id=order_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
