from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_transit_asn_contacts_response_200 import ListTransitAsnContactsResponse200
from typing import cast



def _get_kwargs(
    *,
    asn: int,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["asn"] = asn


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/transit/asn-contacts",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListTransitAsnContactsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListTransitAsnContactsResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListTransitAsnContactsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    asn: int,

) -> Response[Error | ListTransitAsnContactsResponse200]:
    """ List an AS Number's Contacts

     >**Required Scope(s):** transit:create

    The first step of a BGP order. Before we route an AS number, we prove
    you hold it: we email a code to a contact the internet registries list
    for it, and you send the code back. This lists those contacts, masked,
    so you can choose one for `POST /transit/asn-proofs`.

    A private AS number, or one with no contact, answers `422` with the
    reason on `asn`. Registries we cannot read just now answer `503` with
    `Retry-After`. Try again then.

    Args:
        asn (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListTransitAsnContactsResponse200]
     """


    kwargs = _get_kwargs(
        asn=asn,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    asn: int,

) -> Error | ListTransitAsnContactsResponse200 | None:
    """ List an AS Number's Contacts

     >**Required Scope(s):** transit:create

    The first step of a BGP order. Before we route an AS number, we prove
    you hold it: we email a code to a contact the internet registries list
    for it, and you send the code back. This lists those contacts, masked,
    so you can choose one for `POST /transit/asn-proofs`.

    A private AS number, or one with no contact, answers `422` with the
    reason on `asn`. Registries we cannot read just now answer `503` with
    `Retry-After`. Try again then.

    Args:
        asn (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListTransitAsnContactsResponse200
     """


    return sync_detailed(
        client=client,
asn=asn,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    asn: int,

) -> Response[Error | ListTransitAsnContactsResponse200]:
    """ List an AS Number's Contacts

     >**Required Scope(s):** transit:create

    The first step of a BGP order. Before we route an AS number, we prove
    you hold it: we email a code to a contact the internet registries list
    for it, and you send the code back. This lists those contacts, masked,
    so you can choose one for `POST /transit/asn-proofs`.

    A private AS number, or one with no contact, answers `422` with the
    reason on `asn`. Registries we cannot read just now answer `503` with
    `Retry-After`. Try again then.

    Args:
        asn (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListTransitAsnContactsResponse200]
     """


    kwargs = _get_kwargs(
        asn=asn,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    asn: int,

) -> Error | ListTransitAsnContactsResponse200 | None:
    """ List an AS Number's Contacts

     >**Required Scope(s):** transit:create

    The first step of a BGP order. Before we route an AS number, we prove
    you hold it: we email a code to a contact the internet registries list
    for it, and you send the code back. This lists those contacts, masked,
    so you can choose one for `POST /transit/asn-proofs`.

    A private AS number, or one with no contact, answers `422` with the
    reason on `asn`. Registries we cannot read just now answer `503` with
    `Retry-After`. Try again then.

    Args:
        asn (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListTransitAsnContactsResponse200
     """


    return (await asyncio_detailed(
        client=client,
asn=asn,

    )).parsed
