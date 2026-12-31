from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    item_id: UUID,
    *,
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
        "method": "delete",
        "url": "/retail/price-book/items/{item_id}".format(item_id=quote(str(item_id), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | None:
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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    item_id: UUID,
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Remove a Price

     >**Required Scope(s):** retail:delete

    Takes a product out of your price book. Its end users then bill at your
    markup for its type, or else your default markup.

    While you bill your end users, removing it is `422` on `itemId` when
    nothing else would price a live service of an end user you bill. The error
    counts those services and names up to five. Price them another way first,
    or mark the service or the end user not billed.

    Args:
        item_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        item_id=item_id,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    item_id: UUID,
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Remove a Price

     >**Required Scope(s):** retail:delete

    Takes a product out of your price book. Its end users then bill at your
    markup for its type, or else your default markup.

    While you bill your end users, removing it is `422` on `itemId` when
    nothing else would price a live service of an end user you bill. The error
    counts those services and names up to five. Price them another way first,
    or mark the service or the end user not billed.

    Args:
        item_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        item_id=item_id,
client=client,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    item_id: UUID,
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Remove a Price

     >**Required Scope(s):** retail:delete

    Takes a product out of your price book. Its end users then bill at your
    markup for its type, or else your default markup.

    While you bill your end users, removing it is `422` on `itemId` when
    nothing else would price a live service of an end user you bill. The error
    counts those services and names up to five. Price them another way first,
    or mark the service or the end user not billed.

    Args:
        item_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        item_id=item_id,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    item_id: UUID,
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Remove a Price

     >**Required Scope(s):** retail:delete

    Takes a product out of your price book. Its end users then bill at your
    markup for its type, or else your default markup.

    While you bill your end users, removing it is `422` on `itemId` when
    nothing else would price a live service of an end user you bill. The error
    counts those services and names up to five. Price them another way first,
    or mark the service or the end user not billed.

    Args:
        item_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        item_id=item_id,
client=client,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
