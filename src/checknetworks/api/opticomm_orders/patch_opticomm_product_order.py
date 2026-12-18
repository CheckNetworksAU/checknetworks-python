from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.opticomm_carrier_error import OpticommCarrierError
from ...models.opticomm_product_order import OpticommProductOrder
from ...models.patch_opticomm_product_order_body import PatchOpticommProductOrderBody
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    order_id: str,
    *,
    body: PatchOpticommProductOrderBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/opticomm/productOrders/{order_id}".format(order_id=quote(str(order_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Error | OpticommCarrierError | OpticommProductOrder | None:
    if response.status_code == 200:
        response_200 = OpticommProductOrder.from_dict(response.json())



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

    if response.status_code == 422:
        def _parse_response_422(data: object) -> Error | OpticommCarrierError:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_422_type_0 = Error.from_dict(data)



                return response_422_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_422_type_1 = OpticommCarrierError.from_dict(data)



            return response_422_type_1

        response_422 = _parse_response_422(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Error | OpticommCarrierError | OpticommProductOrder]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: PatchOpticommProductOrderBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | Error | OpticommCarrierError | OpticommProductOrder]:
    """ Update Product Order

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Amends an in-flight order, with the carrier's own PATCH semantics. You
    can attach a reserved `appointment`, add a `note`, answer a carrier
    action with a `reasonCode` (resume-info or action-completed), or move
    the `plannedCompletionDate`. `externalId` renames your own reference on
    our side only. The reference the carrier holds is our own and never
    changes.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (PatchOpticommProductOrderBody): At least one amendment key is required.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Error | OpticommCarrierError | OpticommProductOrder]
     """


    kwargs = _get_kwargs(
        order_id=order_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: PatchOpticommProductOrderBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | Error | OpticommCarrierError | OpticommProductOrder | None:
    """ Update Product Order

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Amends an in-flight order, with the carrier's own PATCH semantics. You
    can attach a reserved `appointment`, add a `note`, answer a carrier
    action with a `reasonCode` (resume-info or action-completed), or move
    the `plannedCompletionDate`. `externalId` renames your own reference on
    our side only. The reference the carrier holds is our own and never
    changes.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (PatchOpticommProductOrderBody): At least one amendment key is required.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Error | OpticommCarrierError | OpticommProductOrder
     """


    return sync_detailed(
        order_id=order_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: PatchOpticommProductOrderBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | Error | OpticommCarrierError | OpticommProductOrder]:
    """ Update Product Order

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Amends an in-flight order, with the carrier's own PATCH semantics. You
    can attach a reserved `appointment`, add a `note`, answer a carrier
    action with a `reasonCode` (resume-info or action-completed), or move
    the `plannedCompletionDate`. `externalId` renames your own reference on
    our side only. The reference the carrier holds is our own and never
    changes.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (PatchOpticommProductOrderBody): At least one amendment key is required.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Error | OpticommCarrierError | OpticommProductOrder]
     """


    kwargs = _get_kwargs(
        order_id=order_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: PatchOpticommProductOrderBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | Error | OpticommCarrierError | OpticommProductOrder | None:
    """ Update Product Order

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Amends an in-flight order, with the carrier's own PATCH semantics. You
    can attach a reserved `appointment`, add a `note`, answer a carrier
    action with a `reasonCode` (resume-info or action-completed), or move
    the `plannedCompletionDate`. `externalId` renames your own reference on
    our side only. The reference the carrier holds is our own and never
    changes.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (PatchOpticommProductOrderBody): At least one amendment key is required.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Error | OpticommCarrierError | OpticommProductOrder
     """


    return (await asyncio_detailed(
        order_id=order_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
