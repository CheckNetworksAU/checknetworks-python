from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_data_service_speed_change_body import PostDataServiceSpeedChangeBody
from ...models.post_data_service_speed_change_response_202 import PostDataServiceSpeedChangeResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    body: PostDataServiceSpeedChangeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/services/{ref}/speed-change".format(ref=quote(str(ref), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostDataServiceSpeedChangeResponse202 | None:
    if response.status_code == 202:
        response_202 = PostDataServiceSpeedChangeResponse202.from_dict(response.json())



        return response_202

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostDataServiceSpeedChangeResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PostDataServiceSpeedChangeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataServiceSpeedChangeResponse202]:
    """ Change a Service's Speed

     Changes the service to another speed, as the portal's Change Speed does.
    The call is the same for an NBN and an Opticomm service. It places a
    Modify order with the carrier, so it needs `data:update`.

    Limit: 30 per minute for the account (carrier write).

    Send one of the `bandwidthProductSku` values
    GET /data/services/{ref}/speed-change lists. Any other value is `422`,
    and so is a service that offers no speed change, with the reason.

    `202` says the order is placed. Follow it on GET /data/orders/{id}. The
    service stays live while the change completes, and the
    `order.statusChanged` webhook says when it does. Billing moves to the new
    price from the day it completes, pro-rated.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceSpeedChangeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataServiceSpeedChangeResponse202]
     """


    kwargs = _get_kwargs(
        ref=ref,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PostDataServiceSpeedChangeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataServiceSpeedChangeResponse202 | None:
    """ Change a Service's Speed

     Changes the service to another speed, as the portal's Change Speed does.
    The call is the same for an NBN and an Opticomm service. It places a
    Modify order with the carrier, so it needs `data:update`.

    Limit: 30 per minute for the account (carrier write).

    Send one of the `bandwidthProductSku` values
    GET /data/services/{ref}/speed-change lists. Any other value is `422`,
    and so is a service that offers no speed change, with the reason.

    `202` says the order is placed. Follow it on GET /data/orders/{id}. The
    service stays live while the change completes, and the
    `order.statusChanged` webhook says when it does. Billing moves to the new
    price from the day it completes, pro-rated.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceSpeedChangeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataServiceSpeedChangeResponse202
     """


    return sync_detailed(
        ref=ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PostDataServiceSpeedChangeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataServiceSpeedChangeResponse202]:
    """ Change a Service's Speed

     Changes the service to another speed, as the portal's Change Speed does.
    The call is the same for an NBN and an Opticomm service. It places a
    Modify order with the carrier, so it needs `data:update`.

    Limit: 30 per minute for the account (carrier write).

    Send one of the `bandwidthProductSku` values
    GET /data/services/{ref}/speed-change lists. Any other value is `422`,
    and so is a service that offers no speed change, with the reason.

    `202` says the order is placed. Follow it on GET /data/orders/{id}. The
    service stays live while the change completes, and the
    `order.statusChanged` webhook says when it does. Billing moves to the new
    price from the day it completes, pro-rated.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceSpeedChangeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataServiceSpeedChangeResponse202]
     """


    kwargs = _get_kwargs(
        ref=ref,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PostDataServiceSpeedChangeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataServiceSpeedChangeResponse202 | None:
    """ Change a Service's Speed

     Changes the service to another speed, as the portal's Change Speed does.
    The call is the same for an NBN and an Opticomm service. It places a
    Modify order with the carrier, so it needs `data:update`.

    Limit: 30 per minute for the account (carrier write).

    Send one of the `bandwidthProductSku` values
    GET /data/services/{ref}/speed-change lists. Any other value is `422`,
    and so is a service that offers no speed change, with the reason.

    `202` says the order is placed. Follow it on GET /data/orders/{id}. The
    service stays live while the change completes, and the
    `order.statusChanged` webhook says when it does. Billing moves to the new
    price from the day it completes, pro-rated.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceSpeedChangeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataServiceSpeedChangeResponse202
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
