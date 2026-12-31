from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.put_compliance_outage_procedures_file_body import PutComplianceOutageProceduresFileBody
from ...models.put_compliance_outage_procedures_file_response_200 import PutComplianceOutageProceduresFileResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    body: PutComplianceOutageProceduresFileBody,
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
        "url": "/compliance/outage-procedures/file",
        "params": params,
    }

    _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PutComplianceOutageProceduresFileResponse200 | None:
    if response.status_code == 200:
        response_200 = PutComplianceOutageProceduresFileResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PutComplianceOutageProceduresFileResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PutComplianceOutageProceduresFileBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutComplianceOutageProceduresFileResponse200]:
    """ Publish Outage Procedures PDF

     >**Required Scope(s):** account:update

    Publishes your outage procedures as a PDF, at once, in place of what is
    published now. Send it as the multipart field `file`, up to 10 MB. We
    read the format from the file's content, not its name, and refuse a file
    that fails the virus scan. Your end users download it from your portal.

    Answers `422` while you have no support phone number in your portal
    branding (`supportPhone` on `/end-user-portal/branding`). What you have
    already published stays up.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutComplianceOutageProceduresFileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutComplianceOutageProceduresFileResponse200]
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
    body: PutComplianceOutageProceduresFileBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutComplianceOutageProceduresFileResponse200 | None:
    """ Publish Outage Procedures PDF

     >**Required Scope(s):** account:update

    Publishes your outage procedures as a PDF, at once, in place of what is
    published now. Send it as the multipart field `file`, up to 10 MB. We
    read the format from the file's content, not its name, and refuse a file
    that fails the virus scan. Your end users download it from your portal.

    Answers `422` while you have no support phone number in your portal
    branding (`supportPhone` on `/end-user-portal/branding`). What you have
    already published stays up.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutComplianceOutageProceduresFileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutComplianceOutageProceduresFileResponse200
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
    body: PutComplianceOutageProceduresFileBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutComplianceOutageProceduresFileResponse200]:
    """ Publish Outage Procedures PDF

     >**Required Scope(s):** account:update

    Publishes your outage procedures as a PDF, at once, in place of what is
    published now. Send it as the multipart field `file`, up to 10 MB. We
    read the format from the file's content, not its name, and refuse a file
    that fails the virus scan. Your end users download it from your portal.

    Answers `422` while you have no support phone number in your portal
    branding (`supportPhone` on `/end-user-portal/branding`). What you have
    already published stays up.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutComplianceOutageProceduresFileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutComplianceOutageProceduresFileResponse200]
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
    body: PutComplianceOutageProceduresFileBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutComplianceOutageProceduresFileResponse200 | None:
    """ Publish Outage Procedures PDF

     >**Required Scope(s):** account:update

    Publishes your outage procedures as a PDF, at once, in place of what is
    published now. Send it as the multipart field `file`, up to 10 MB. We
    read the format from the file's content, not its name, and refuse a file
    that fails the virus scan. Your end users download it from your portal.

    Answers `422` while you have no support phone number in your portal
    branding (`supportPhone` on `/end-user-portal/branding`). What you have
    already published stays up.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutComplianceOutageProceduresFileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutComplianceOutageProceduresFileResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
