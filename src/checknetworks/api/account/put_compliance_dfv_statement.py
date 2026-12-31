from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.put_compliance_dfv_statement_body import PutComplianceDfvStatementBody
from ...models.put_compliance_dfv_statement_response_200 import PutComplianceDfvStatementResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    body: PutComplianceDfvStatementBody,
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
        "url": "/compliance/dfv-statement",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PutComplianceDfvStatementResponse200 | None:
    if response.status_code == 200:
        response_200 = PutComplianceDfvStatementResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PutComplianceDfvStatementResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PutComplianceDfvStatementBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutComplianceDfvStatementResponse200]:
    """ Update Family Violence Statement

     >**Required Scope(s):** account:update

    Saves the statement's text. A field you leave out keeps its value. Send
    null or an empty string to clear one.

    Approval belongs to the wording that was approved, so changing any of
    the six wording fields needs a new one, and `approvalRevoked` says so.
    Nothing is taken down: a published statement stays on your portal as it
    was, in `live`, until the change is approved and published there.
    `interimNotice` and `supportAvailableFrom` are saved at once and do not
    touch approval.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutComplianceDfvStatementBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutComplianceDfvStatementResponse200]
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
    body: PutComplianceDfvStatementBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutComplianceDfvStatementResponse200 | None:
    """ Update Family Violence Statement

     >**Required Scope(s):** account:update

    Saves the statement's text. A field you leave out keeps its value. Send
    null or an empty string to clear one.

    Approval belongs to the wording that was approved, so changing any of
    the six wording fields needs a new one, and `approvalRevoked` says so.
    Nothing is taken down: a published statement stays on your portal as it
    was, in `live`, until the change is approved and published there.
    `interimNotice` and `supportAvailableFrom` are saved at once and do not
    touch approval.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutComplianceDfvStatementBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutComplianceDfvStatementResponse200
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
    body: PutComplianceDfvStatementBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutComplianceDfvStatementResponse200]:
    """ Update Family Violence Statement

     >**Required Scope(s):** account:update

    Saves the statement's text. A field you leave out keeps its value. Send
    null or an empty string to clear one.

    Approval belongs to the wording that was approved, so changing any of
    the six wording fields needs a new one, and `approvalRevoked` says so.
    Nothing is taken down: a published statement stays on your portal as it
    was, in `live`, until the change is approved and published there.
    `interimNotice` and `supportAvailableFrom` are saved at once and do not
    touch approval.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutComplianceDfvStatementBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutComplianceDfvStatementResponse200]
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
    body: PutComplianceDfvStatementBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutComplianceDfvStatementResponse200 | None:
    """ Update Family Violence Statement

     >**Required Scope(s):** account:update

    Saves the statement's text. A field you leave out keeps its value. Send
    null or an empty string to clear one.

    Approval belongs to the wording that was approved, so changing any of
    the six wording fields needs a new one, and `approvalRevoked` says so.
    Nothing is taken down: a published statement stays on your portal as it
    was, in `live`, until the change is approved and published there.
    `interimNotice` and `supportAvailableFrom` are saved at once and do not
    touch approval.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (PutComplianceDfvStatementBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutComplianceDfvStatementResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
