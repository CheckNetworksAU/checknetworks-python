from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_disconnect_product_body import PostDisconnectProductBody
from ...models.post_disconnect_product_response_200 import PostDisconnectProductResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PostDisconnectProductBody,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    params["endUserRequested"] = end_user_requested

    params["forNonPayment"] = for_non_payment


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/nbn/orders/disconnect_product",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostDisconnectProductResponse200 | None:
    if response.status_code == 200:
        response_200 = PostDisconnectProductResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostDisconnectProductResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostDisconnectProductBody,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDisconnectProductResponse200]:
    """ Submit a Disconnect order for a specific Product Instance

     Submits an order to disconnect one of your active services.

    Limit: 30 per minute for the account (carrier write).

    We accept the order at once and process it in the background. The service
    is not disconnected when this call returns. The response has the order
    number and its current status.

    A service still in its contract term is charged early termination. To see
    the charge before you disconnect, call
    GET /data/services/{ref}/disconnect-quote.

    Args:
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):
        body (PostDisconnectProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDisconnectProductResponse200]
     """


    kwargs = _get_kwargs(
        body=body,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: PostDisconnectProductBody,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDisconnectProductResponse200 | None:
    """ Submit a Disconnect order for a specific Product Instance

     Submits an order to disconnect one of your active services.

    Limit: 30 per minute for the account (carrier write).

    We accept the order at once and process it in the background. The service
    is not disconnected when this call returns. The response has the order
    number and its current status.

    A service still in its contract term is charged early termination. To see
    the charge before you disconnect, call
    GET /data/services/{ref}/disconnect-quote.

    Args:
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):
        body (PostDisconnectProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDisconnectProductResponse200
     """


    return sync_detailed(
        client=client,
body=body,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostDisconnectProductBody,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDisconnectProductResponse200]:
    """ Submit a Disconnect order for a specific Product Instance

     Submits an order to disconnect one of your active services.

    Limit: 30 per minute for the account (carrier write).

    We accept the order at once and process it in the background. The service
    is not disconnected when this call returns. The response has the order
    number and its current status.

    A service still in its contract term is charged early termination. To see
    the charge before you disconnect, call
    GET /data/services/{ref}/disconnect-quote.

    Args:
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):
        body (PostDisconnectProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDisconnectProductResponse200]
     """


    kwargs = _get_kwargs(
        body=body,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PostDisconnectProductBody,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDisconnectProductResponse200 | None:
    """ Submit a Disconnect order for a specific Product Instance

     Submits an order to disconnect one of your active services.

    Limit: 30 per minute for the account (carrier write).

    We accept the order at once and process it in the background. The service
    is not disconnected when this call returns. The response has the order
    number and its current status.

    A service still in its contract term is charged early termination. To see
    the charge before you disconnect, call
    GET /data/services/{ref}/disconnect-quote.

    Args:
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):
        body (PostDisconnectProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDisconnectProductResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
idempotency_key=idempotency_key,

    )).parsed
