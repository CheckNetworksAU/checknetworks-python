from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.patch_transit_service_body import PatchTransitServiceBody
from ...models.patch_transit_service_response_200 import PatchTransitServiceResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    service_number: str,
    *,
    body: PatchTransitServiceBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/transit/services/{service_number}".format(service_number=quote(str(service_number), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PatchTransitServiceResponse200 | None:
    if response.status_code == 200:
        response_200 = PatchTransitServiceResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PatchTransitServiceResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    service_number: str,
    *,
    client: AuthenticatedClient,
    body: PatchTransitServiceBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchTransitServiceResponse200]:
    """ Set an IP Transit Service's Own Reference

     >**Required Scope(s):** transit:update

    Sets your own `externalRef` and `metadata` on the service, however it
    was ordered: by API, in the portal or by our staff. You can then find it
    by your own id, and the `service.*` events about it carry them. Send
    either or both. We keep one you leave out, and null clears it. To raise
    the commit or burst, use `POST /transit/services/{serviceNumber}/change`.

    An `externalRef` that another of your transit services, or a transit
    order not yet built, holds is `422`. Find the service again with `GET
    /transit/services?externalRef=`. Another account's service answers
    `404`.

    Args:
        service_number (str):
        idempotency_key (str | Unset):
        body (PatchTransitServiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchTransitServiceResponse200]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    service_number: str,
    *,
    client: AuthenticatedClient,
    body: PatchTransitServiceBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchTransitServiceResponse200 | None:
    """ Set an IP Transit Service's Own Reference

     >**Required Scope(s):** transit:update

    Sets your own `externalRef` and `metadata` on the service, however it
    was ordered: by API, in the portal or by our staff. You can then find it
    by your own id, and the `service.*` events about it carry them. Send
    either or both. We keep one you leave out, and null clears it. To raise
    the commit or burst, use `POST /transit/services/{serviceNumber}/change`.

    An `externalRef` that another of your transit services, or a transit
    order not yet built, holds is `422`. Find the service again with `GET
    /transit/services?externalRef=`. Another account's service answers
    `404`.

    Args:
        service_number (str):
        idempotency_key (str | Unset):
        body (PatchTransitServiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchTransitServiceResponse200
     """


    return sync_detailed(
        service_number=service_number,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    service_number: str,
    *,
    client: AuthenticatedClient,
    body: PatchTransitServiceBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchTransitServiceResponse200]:
    """ Set an IP Transit Service's Own Reference

     >**Required Scope(s):** transit:update

    Sets your own `externalRef` and `metadata` on the service, however it
    was ordered: by API, in the portal or by our staff. You can then find it
    by your own id, and the `service.*` events about it carry them. Send
    either or both. We keep one you leave out, and null clears it. To raise
    the commit or burst, use `POST /transit/services/{serviceNumber}/change`.

    An `externalRef` that another of your transit services, or a transit
    order not yet built, holds is `422`. Find the service again with `GET
    /transit/services?externalRef=`. Another account's service answers
    `404`.

    Args:
        service_number (str):
        idempotency_key (str | Unset):
        body (PatchTransitServiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchTransitServiceResponse200]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    service_number: str,
    *,
    client: AuthenticatedClient,
    body: PatchTransitServiceBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchTransitServiceResponse200 | None:
    """ Set an IP Transit Service's Own Reference

     >**Required Scope(s):** transit:update

    Sets your own `externalRef` and `metadata` on the service, however it
    was ordered: by API, in the portal or by our staff. You can then find it
    by your own id, and the `service.*` events about it carry them. Send
    either or both. We keep one you leave out, and null clears it. To raise
    the commit or burst, use `POST /transit/services/{serviceNumber}/change`.

    An `externalRef` that another of your transit services, or a transit
    order not yet built, holds is `422`. Find the service again with `GET
    /transit/services?externalRef=`. Another account's service answers
    `404`.

    Args:
        service_number (str):
        idempotency_key (str | Unset):
        body (PatchTransitServiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchTransitServiceResponse200
     """


    return (await asyncio_detailed(
        service_number=service_number,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
