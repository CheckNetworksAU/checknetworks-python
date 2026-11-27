from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    service_number: str,
    blackhole_id: UUID,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/transit/services/{service_number}/blackholes/{blackhole_id}".format(service_number=quote(str(service_number), safe=""),blackhole_id=quote(str(blackhole_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    service_number: str,
    blackhole_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Release a Blackhole (Not Available Yet)

     **Not available yet.** IP transit is not offered by API yet. This
    endpoint answers `404`, and `transit:delete` cannot be granted until it
    is.

    >**Required Scope(s):** transit:delete

    Releases a blackhole now, before it expires. Traffic to the address
    resumes within a minute or two. A blackhole that has already been
    released or has expired answers `404`.

    You can release a blackhole you placed (`placedBy` is `customer`). One
    Check Networks placed answers `422`. Contact support to have it lifted.

    Args:
        service_number (str):
        blackhole_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
blackhole_id=blackhole_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    service_number: str,
    blackhole_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Release a Blackhole (Not Available Yet)

     **Not available yet.** IP transit is not offered by API yet. This
    endpoint answers `404`, and `transit:delete` cannot be granted until it
    is.

    >**Required Scope(s):** transit:delete

    Releases a blackhole now, before it expires. Traffic to the address
    resumes within a minute or two. A blackhole that has already been
    released or has expired answers `404`.

    You can release a blackhole you placed (`placedBy` is `customer`). One
    Check Networks placed answers `422`. Contact support to have it lifted.

    Args:
        service_number (str):
        blackhole_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        service_number=service_number,
blackhole_id=blackhole_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    service_number: str,
    blackhole_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Release a Blackhole (Not Available Yet)

     **Not available yet.** IP transit is not offered by API yet. This
    endpoint answers `404`, and `transit:delete` cannot be granted until it
    is.

    >**Required Scope(s):** transit:delete

    Releases a blackhole now, before it expires. Traffic to the address
    resumes within a minute or two. A blackhole that has already been
    released or has expired answers `404`.

    You can release a blackhole you placed (`placedBy` is `customer`). One
    Check Networks placed answers `422`. Contact support to have it lifted.

    Args:
        service_number (str):
        blackhole_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
blackhole_id=blackhole_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    service_number: str,
    blackhole_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Release a Blackhole (Not Available Yet)

     **Not available yet.** IP transit is not offered by API yet. This
    endpoint answers `404`, and `transit:delete` cannot be granted until it
    is.

    >**Required Scope(s):** transit:delete

    Releases a blackhole now, before it expires. Traffic to the address
    resumes within a minute or two. A blackhole that has already been
    released or has expired answers `404`.

    You can release a blackhole you placed (`placedBy` is `customer`). One
    Check Networks placed answers `422`. Contact support to have it lifted.

    Args:
        service_number (str):
        blackhole_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        service_number=service_number,
blackhole_id=blackhole_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
