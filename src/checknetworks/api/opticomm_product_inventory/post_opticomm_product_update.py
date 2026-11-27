from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.opticomm_product import OpticommProduct
from ...models.post_opticomm_product_update_body import PostOpticommProductUpdateBody
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    product_id: str,
    *,
    body: PostOpticommProductUpdateBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/opticomm/product/update/{product_id}".format(product_id=quote(str(product_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | list[OpticommProduct] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = OpticommProduct.from_dict(response_200_item_data)



            response_200.append(response_200_item)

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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | list[OpticommProduct]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    product_id: str,
    *,
    client: AuthenticatedClient,
    body: PostOpticommProductUpdateBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | list[OpticommProduct]]:
    """ Change the ID of a Service

     >**Required Scope(s):** data:update

    Rename YOUR reference for the service. The change applies on the Check
    Networks side only — the carrier-side name is Check Networks' own
    reference and never changes. Returns the updated document, as the
    upstream operation does.

    Args:
        product_id (str):
        idempotency_key (str | Unset):
        body (PostOpticommProductUpdateBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[OpticommProduct]]
     """


    kwargs = _get_kwargs(
        product_id=product_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    product_id: str,
    *,
    client: AuthenticatedClient,
    body: PostOpticommProductUpdateBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | list[OpticommProduct] | None:
    """ Change the ID of a Service

     >**Required Scope(s):** data:update

    Rename YOUR reference for the service. The change applies on the Check
    Networks side only — the carrier-side name is Check Networks' own
    reference and never changes. Returns the updated document, as the
    upstream operation does.

    Args:
        product_id (str):
        idempotency_key (str | Unset):
        body (PostOpticommProductUpdateBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[OpticommProduct]
     """


    return sync_detailed(
        product_id=product_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    product_id: str,
    *,
    client: AuthenticatedClient,
    body: PostOpticommProductUpdateBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | list[OpticommProduct]]:
    """ Change the ID of a Service

     >**Required Scope(s):** data:update

    Rename YOUR reference for the service. The change applies on the Check
    Networks side only — the carrier-side name is Check Networks' own
    reference and never changes. Returns the updated document, as the
    upstream operation does.

    Args:
        product_id (str):
        idempotency_key (str | Unset):
        body (PostOpticommProductUpdateBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[OpticommProduct]]
     """


    kwargs = _get_kwargs(
        product_id=product_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    product_id: str,
    *,
    client: AuthenticatedClient,
    body: PostOpticommProductUpdateBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | list[OpticommProduct] | None:
    """ Change the ID of a Service

     >**Required Scope(s):** data:update

    Rename YOUR reference for the service. The change applies on the Check
    Networks side only — the carrier-side name is Check Networks' own
    reference and never changes. Returns the updated document, as the
    upstream operation does.

    Args:
        product_id (str):
        idempotency_key (str | Unset):
        body (PostOpticommProductUpdateBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[OpticommProduct]
     """


    return (await asyncio_detailed(
        product_id=product_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
