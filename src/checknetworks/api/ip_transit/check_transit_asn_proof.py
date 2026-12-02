from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.check_transit_asn_proof_body import CheckTransitAsnProofBody
from ...models.check_transit_asn_proof_response_200 import CheckTransitAsnProofResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    proof_id: int,
    *,
    body: CheckTransitAsnProofBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/transit/asn-proofs/{proof_id}/check".format(proof_id=quote(str(proof_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CheckTransitAsnProofResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = CheckTransitAsnProofResponse200.from_dict(response.json())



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

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CheckTransitAsnProofResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    proof_id: int,
    *,
    client: AuthenticatedClient,
    body: CheckTransitAsnProofBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CheckTransitAsnProofResponse200 | Error]:
    """ Check an AS Number Proof Code

     >**Required Scope(s):** transit:create

    A try at the code we emailed. A wrong code is not an error: `verified`
    is false and `outcome` says why. `wrong` means try again; `expired`,
    `tries` (too many wrong tries), `replaced` (a newer code was sent) and
    `used` mean send a new code. Another account's proof answers `404`.

    Args:
        proof_id (int):
        idempotency_key (str | Unset):
        body (CheckTransitAsnProofBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckTransitAsnProofResponse200 | Error]
     """


    kwargs = _get_kwargs(
        proof_id=proof_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    proof_id: int,
    *,
    client: AuthenticatedClient,
    body: CheckTransitAsnProofBody,
    idempotency_key: str | Unset = UNSET,

) -> CheckTransitAsnProofResponse200 | Error | None:
    """ Check an AS Number Proof Code

     >**Required Scope(s):** transit:create

    A try at the code we emailed. A wrong code is not an error: `verified`
    is false and `outcome` says why. `wrong` means try again; `expired`,
    `tries` (too many wrong tries), `replaced` (a newer code was sent) and
    `used` mean send a new code. Another account's proof answers `404`.

    Args:
        proof_id (int):
        idempotency_key (str | Unset):
        body (CheckTransitAsnProofBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckTransitAsnProofResponse200 | Error
     """


    return sync_detailed(
        proof_id=proof_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    proof_id: int,
    *,
    client: AuthenticatedClient,
    body: CheckTransitAsnProofBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CheckTransitAsnProofResponse200 | Error]:
    """ Check an AS Number Proof Code

     >**Required Scope(s):** transit:create

    A try at the code we emailed. A wrong code is not an error: `verified`
    is false and `outcome` says why. `wrong` means try again; `expired`,
    `tries` (too many wrong tries), `replaced` (a newer code was sent) and
    `used` mean send a new code. Another account's proof answers `404`.

    Args:
        proof_id (int):
        idempotency_key (str | Unset):
        body (CheckTransitAsnProofBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckTransitAsnProofResponse200 | Error]
     """


    kwargs = _get_kwargs(
        proof_id=proof_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    proof_id: int,
    *,
    client: AuthenticatedClient,
    body: CheckTransitAsnProofBody,
    idempotency_key: str | Unset = UNSET,

) -> CheckTransitAsnProofResponse200 | Error | None:
    """ Check an AS Number Proof Code

     >**Required Scope(s):** transit:create

    A try at the code we emailed. A wrong code is not an error: `verified`
    is false and `outcome` says why. `wrong` means try again; `expired`,
    `tries` (too many wrong tries), `replaced` (a newer code was sent) and
    `used` mean send a new code. Another account's proof answers `404`.

    Args:
        proof_id (int):
        idempotency_key (str | Unset):
        body (CheckTransitAsnProofBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckTransitAsnProofResponse200 | Error
     """


    return (await asyncio_detailed(
        proof_id=proof_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
