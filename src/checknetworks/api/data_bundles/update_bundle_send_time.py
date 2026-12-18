from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_bundle_send_time_body import UpdateBundleSendTimeBody
from ...models.update_bundle_send_time_response_200 import UpdateBundleSendTimeResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: UpdateBundleSendTimeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/bundles/{id}/send-time".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateBundleSendTimeResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateBundleSendTimeResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateBundleSendTimeResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateBundleSendTimeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateBundleSendTimeResponse200]:
    """ Change a bundle's send time

     >**Required Scope(s):** data:update

    Moves everything a bundle's submit holds for later to a new time, all
    together. That is its orders, number orders and trunk, held with `sendAt`
    on `POST /bundles/{id}/submit`. The new time must be at least 15 minutes
    and at most 30 days away. Nothing goes to a carrier and nothing is
    provisioned. An order already sent is left as it is.

    A bundle holding nothing for a later time answers `409`. A time outside
    the window answers `422` on `sendAt`.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (UpdateBundleSendTimeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateBundleSendTimeResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateBundleSendTimeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateBundleSendTimeResponse200 | None:
    """ Change a bundle's send time

     >**Required Scope(s):** data:update

    Moves everything a bundle's submit holds for later to a new time, all
    together. That is its orders, number orders and trunk, held with `sendAt`
    on `POST /bundles/{id}/submit`. The new time must be at least 15 minutes
    and at most 30 days away. Nothing goes to a carrier and nothing is
    provisioned. An order already sent is left as it is.

    A bundle holding nothing for a later time answers `409`. A time outside
    the window answers `422` on `sendAt`.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (UpdateBundleSendTimeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateBundleSendTimeResponse200
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateBundleSendTimeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateBundleSendTimeResponse200]:
    """ Change a bundle's send time

     >**Required Scope(s):** data:update

    Moves everything a bundle's submit holds for later to a new time, all
    together. That is its orders, number orders and trunk, held with `sendAt`
    on `POST /bundles/{id}/submit`. The new time must be at least 15 minutes
    and at most 30 days away. Nothing goes to a carrier and nothing is
    provisioned. An order already sent is left as it is.

    A bundle holding nothing for a later time answers `409`. A time outside
    the window answers `422` on `sendAt`.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (UpdateBundleSendTimeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateBundleSendTimeResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateBundleSendTimeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateBundleSendTimeResponse200 | None:
    """ Change a bundle's send time

     >**Required Scope(s):** data:update

    Moves everything a bundle's submit holds for later to a new time, all
    together. That is its orders, number orders and trunk, held with `sendAt`
    on `POST /bundles/{id}/submit`. The new time must be at least 15 minutes
    and at most 30 days away. Nothing goes to a carrier and nothing is
    provisioned. An order already sent is left as it is.

    A bundle holding nothing for a later time answers `409`. A time outside
    the window answers `422` on `sendAt`.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (UpdateBundleSendTimeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateBundleSendTimeResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
