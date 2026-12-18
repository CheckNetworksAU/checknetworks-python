from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.send_transit_asn_proof_body import SendTransitAsnProofBody
from ...models.send_transit_asn_proof_response_201 import SendTransitAsnProofResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: SendTransitAsnProofBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/transit/asn-proofs",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SendTransitAsnProofResponse201 | None:
    if response.status_code == 201:
        response_201 = SendTransitAsnProofResponse201.from_dict(response.json())



        return response_201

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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SendTransitAsnProofResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SendTransitAsnProofBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SendTransitAsnProofResponse201]:
    """ Send an AS Number Proof Code

     >**Required Scope(s):** transit:create

    Emails a code for the AS number to one of the contacts `GET
    /transit/asn-contacts` listed. Send the code to `POST
    /transit/asn-proofs/{proofId}/check`. Once it passes, give the proof's
    `id` as `asnProofId` on `POST /transit/orders`.

    Sending again sends a new code, and the last one no longer works. A
    contact that is not one listed for the AS number answers `422` with the
    reason on `contactId`. Too many codes for one AS number in an hour, or
    for your account in a day, answer `429` with `Retry-After`. A code we
    could not send, or registries we cannot read just now, answer `503`
    with `Retry-After`.

    Args:
        idempotency_key (str | Unset):
        body (SendTransitAsnProofBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendTransitAsnProofResponse201]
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
    body: SendTransitAsnProofBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SendTransitAsnProofResponse201 | None:
    """ Send an AS Number Proof Code

     >**Required Scope(s):** transit:create

    Emails a code for the AS number to one of the contacts `GET
    /transit/asn-contacts` listed. Send the code to `POST
    /transit/asn-proofs/{proofId}/check`. Once it passes, give the proof's
    `id` as `asnProofId` on `POST /transit/orders`.

    Sending again sends a new code, and the last one no longer works. A
    contact that is not one listed for the AS number answers `422` with the
    reason on `contactId`. Too many codes for one AS number in an hour, or
    for your account in a day, answer `429` with `Retry-After`. A code we
    could not send, or registries we cannot read just now, answer `503`
    with `Retry-After`.

    Args:
        idempotency_key (str | Unset):
        body (SendTransitAsnProofBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendTransitAsnProofResponse201
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SendTransitAsnProofBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SendTransitAsnProofResponse201]:
    """ Send an AS Number Proof Code

     >**Required Scope(s):** transit:create

    Emails a code for the AS number to one of the contacts `GET
    /transit/asn-contacts` listed. Send the code to `POST
    /transit/asn-proofs/{proofId}/check`. Once it passes, give the proof's
    `id` as `asnProofId` on `POST /transit/orders`.

    Sending again sends a new code, and the last one no longer works. A
    contact that is not one listed for the AS number answers `422` with the
    reason on `contactId`. Too many codes for one AS number in an hour, or
    for your account in a day, answer `429` with `Retry-After`. A code we
    could not send, or registries we cannot read just now, answer `503`
    with `Retry-After`.

    Args:
        idempotency_key (str | Unset):
        body (SendTransitAsnProofBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendTransitAsnProofResponse201]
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
    body: SendTransitAsnProofBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SendTransitAsnProofResponse201 | None:
    """ Send an AS Number Proof Code

     >**Required Scope(s):** transit:create

    Emails a code for the AS number to one of the contacts `GET
    /transit/asn-contacts` listed. Send the code to `POST
    /transit/asn-proofs/{proofId}/check`. Once it passes, give the proof's
    `id` as `asnProofId` on `POST /transit/orders`.

    Sending again sends a new code, and the last one no longer works. A
    contact that is not one listed for the AS number answers `422` with the
    reason on `contactId`. Too many codes for one AS number in an hour, or
    for your account in a day, answer `429` with `Retry-After`. A code we
    could not send, or registries we cannot read just now, answer `503`
    with `Retry-After`.

    Args:
        idempotency_key (str | Unset):
        body (SendTransitAsnProofBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendTransitAsnProofResponse201
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
