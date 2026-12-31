from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_retail_default_markup_body import SetRetailDefaultMarkupBody
from ...models.set_retail_default_markup_response_200 import SetRetailDefaultMarkupResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    body: SetRetailDefaultMarkupBody,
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
        "url": "/retail/price-book/markup",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SetRetailDefaultMarkupResponse200 | None:
    if response.status_code == 200:
        response_200 = SetRetailDefaultMarkupResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SetRetailDefaultMarkupResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SetRetailDefaultMarkupBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetRetailDefaultMarkupResponse200]:
    """ Set the Default Markup

     >**Required Scope(s):** retail:update

    Sets or clears your default markup, your markups by product type, or
    both. A product you have not priced bills at what we charge you plus
    its type's markup, or else the default markup. With neither, a product
    you have not priced bills nothing, and its end user's invoice is held for
    you to approve. A price you set for a product or a service always wins
    over a markup.

    A call with no call plan bills at what we charged you for it plus its
    call category's markup, such as `au_mobile_calls`, or else the default
    markup. A call plan always wins. Send at least one of the two fields. A
    field you leave out stays as it is.

    While you bill your end users, clearing the default or a type's markup
    is `422` on `defaultMarkupPct` when it would leave a live service of an
    end user you bill with nothing to price it. The error counts those
    services and names up to five. Nothing is changed. We check both fields
    together, so a type's markup set in the same request counts.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (SetRetailDefaultMarkupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetRetailDefaultMarkupResponse200]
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
    body: SetRetailDefaultMarkupBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetRetailDefaultMarkupResponse200 | None:
    """ Set the Default Markup

     >**Required Scope(s):** retail:update

    Sets or clears your default markup, your markups by product type, or
    both. A product you have not priced bills at what we charge you plus
    its type's markup, or else the default markup. With neither, a product
    you have not priced bills nothing, and its end user's invoice is held for
    you to approve. A price you set for a product or a service always wins
    over a markup.

    A call with no call plan bills at what we charged you for it plus its
    call category's markup, such as `au_mobile_calls`, or else the default
    markup. A call plan always wins. Send at least one of the two fields. A
    field you leave out stays as it is.

    While you bill your end users, clearing the default or a type's markup
    is `422` on `defaultMarkupPct` when it would leave a live service of an
    end user you bill with nothing to price it. The error counts those
    services and names up to five. Nothing is changed. We check both fields
    together, so a type's markup set in the same request counts.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (SetRetailDefaultMarkupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetRetailDefaultMarkupResponse200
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
    body: SetRetailDefaultMarkupBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetRetailDefaultMarkupResponse200]:
    """ Set the Default Markup

     >**Required Scope(s):** retail:update

    Sets or clears your default markup, your markups by product type, or
    both. A product you have not priced bills at what we charge you plus
    its type's markup, or else the default markup. With neither, a product
    you have not priced bills nothing, and its end user's invoice is held for
    you to approve. A price you set for a product or a service always wins
    over a markup.

    A call with no call plan bills at what we charged you for it plus its
    call category's markup, such as `au_mobile_calls`, or else the default
    markup. A call plan always wins. Send at least one of the two fields. A
    field you leave out stays as it is.

    While you bill your end users, clearing the default or a type's markup
    is `422` on `defaultMarkupPct` when it would leave a live service of an
    end user you bill with nothing to price it. The error counts those
    services and names up to five. Nothing is changed. We check both fields
    together, so a type's markup set in the same request counts.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (SetRetailDefaultMarkupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetRetailDefaultMarkupResponse200]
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
    body: SetRetailDefaultMarkupBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetRetailDefaultMarkupResponse200 | None:
    """ Set the Default Markup

     >**Required Scope(s):** retail:update

    Sets or clears your default markup, your markups by product type, or
    both. A product you have not priced bills at what we charge you plus
    its type's markup, or else the default markup. With neither, a product
    you have not priced bills nothing, and its end user's invoice is held for
    you to approve. A price you set for a product or a service always wins
    over a markup.

    A call with no call plan bills at what we charged you for it plus its
    call category's markup, such as `au_mobile_calls`, or else the default
    markup. A call plan always wins. Send at least one of the two fields. A
    field you leave out stays as it is.

    While you bill your end users, clearing the default or a type's markup
    is `422` on `defaultMarkupPct` when it would leave a live service of an
    end user you bill with nothing to price it. The error counts those
    services and names up to five. Nothing is changed. We check both fields
    together, so a type's markup set in the same request counts.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (SetRetailDefaultMarkupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetRetailDefaultMarkupResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
