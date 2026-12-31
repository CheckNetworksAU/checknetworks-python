from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.put_compliance_complaints_process_body import PutComplianceComplaintsProcessBody
from ...models.put_compliance_complaints_process_response_200 import PutComplianceComplaintsProcessResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    body: PutComplianceComplaintsProcessBody,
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
        "url": "/compliance/complaints-process",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PutComplianceComplaintsProcessResponse200 | None:
    if response.status_code == 200:
        response_200 = PutComplianceComplaintsProcessResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PutComplianceComplaintsProcessResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PutComplianceComplaintsProcessBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutComplianceComplaintsProcessResponse200]:
    """ Update Complaints Process

     >**Required Scope(s):** account:update

    Saves the process. A field you leave out keeps its value. Send null or an
    empty string to clear one.

    Approval belongs to the summaries that were approved. Changing either
    summary revokes it and takes the process off your portal, which closes
    the portal to your end users until it is approved and published again.
    `approvalRevoked` says when that happened.
    The contact and outage details do not touch approval.

    Publishing needs a phone number, postal address, email address, web
    address and hours. Any of them but the postal address can come from your
    portal branding.

    `contactUrl` and `outageProceduresUrl` must be `http` or `https`
    addresses, because we publish them as links. An `outageProceduresUrl`
    publishes that link as your outage procedures at once, in place of what
    is published now. A new link needs a support phone number in your portal
    branding first: without one the request answers `422` and saves nothing.
    Null takes a published link down, and leaves a PDF or our template as it
    is.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutComplianceComplaintsProcessBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutComplianceComplaintsProcessResponse200]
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
    body: PutComplianceComplaintsProcessBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutComplianceComplaintsProcessResponse200 | None:
    """ Update Complaints Process

     >**Required Scope(s):** account:update

    Saves the process. A field you leave out keeps its value. Send null or an
    empty string to clear one.

    Approval belongs to the summaries that were approved. Changing either
    summary revokes it and takes the process off your portal, which closes
    the portal to your end users until it is approved and published again.
    `approvalRevoked` says when that happened.
    The contact and outage details do not touch approval.

    Publishing needs a phone number, postal address, email address, web
    address and hours. Any of them but the postal address can come from your
    portal branding.

    `contactUrl` and `outageProceduresUrl` must be `http` or `https`
    addresses, because we publish them as links. An `outageProceduresUrl`
    publishes that link as your outage procedures at once, in place of what
    is published now. A new link needs a support phone number in your portal
    branding first: without one the request answers `422` and saves nothing.
    Null takes a published link down, and leaves a PDF or our template as it
    is.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutComplianceComplaintsProcessBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutComplianceComplaintsProcessResponse200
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
    body: PutComplianceComplaintsProcessBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutComplianceComplaintsProcessResponse200]:
    """ Update Complaints Process

     >**Required Scope(s):** account:update

    Saves the process. A field you leave out keeps its value. Send null or an
    empty string to clear one.

    Approval belongs to the summaries that were approved. Changing either
    summary revokes it and takes the process off your portal, which closes
    the portal to your end users until it is approved and published again.
    `approvalRevoked` says when that happened.
    The contact and outage details do not touch approval.

    Publishing needs a phone number, postal address, email address, web
    address and hours. Any of them but the postal address can come from your
    portal branding.

    `contactUrl` and `outageProceduresUrl` must be `http` or `https`
    addresses, because we publish them as links. An `outageProceduresUrl`
    publishes that link as your outage procedures at once, in place of what
    is published now. A new link needs a support phone number in your portal
    branding first: without one the request answers `422` and saves nothing.
    Null takes a published link down, and leaves a PDF or our template as it
    is.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutComplianceComplaintsProcessBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutComplianceComplaintsProcessResponse200]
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
    body: PutComplianceComplaintsProcessBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutComplianceComplaintsProcessResponse200 | None:
    """ Update Complaints Process

     >**Required Scope(s):** account:update

    Saves the process. A field you leave out keeps its value. Send null or an
    empty string to clear one.

    Approval belongs to the summaries that were approved. Changing either
    summary revokes it and takes the process off your portal, which closes
    the portal to your end users until it is approved and published again.
    `approvalRevoked` says when that happened.
    The contact and outage details do not touch approval.

    Publishing needs a phone number, postal address, email address, web
    address and hours. Any of them but the postal address can come from your
    portal branding.

    `contactUrl` and `outageProceduresUrl` must be `http` or `https`
    addresses, because we publish them as links. An `outageProceduresUrl`
    publishes that link as your outage procedures at once, in place of what
    is published now. A new link needs a support phone number in your portal
    branding first: without one the request answers `422` and saves nothing.
    Null takes a published link down, and leaves a PDF or our template as it
    is.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutComplianceComplaintsProcessBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutComplianceComplaintsProcessResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
