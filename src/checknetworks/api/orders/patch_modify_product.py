from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.patch_modify_product_body import PatchModifyProductBody
from ...models.patch_modify_product_response_200 import PatchModifyProductResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    product_instance_ref: str,
    *,
    body: PatchModifyProductBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/nbn/orders/products/{product_instance_ref}".format(product_instance_ref=quote(str(product_instance_ref), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PatchModifyProductResponse200 | None:
    if response.status_code == 200:
        response_200 = PatchModifyProductResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PatchModifyProductResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    product_instance_ref: str,
    *,
    client: AuthenticatedClient,
    body: PatchModifyProductBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchModifyProductResponse200]:
    """ Submit a Modify Order to change the speed of an active NBN Product

     Submits a Modify order that changes the speed of one of your active NBN
    services. It is the same change as POST /data/services/{ref}/speed-change,
    under the same rules, answered as the carrier's ProductOrder.

    Limit: 30 per minute for the account (carrier write).

    Send as `productSku` one of the `bandwidthProductSku` values
    GET /data/services/{ref}/speed-change lists for the service. Any other
    value is `422`, and so is a service that offers no speed change, with the
    reason.

    The speed is the only attribute a Modify order changes today. The other
    Modify attributes are listed below as the carrier has them, each marked
    **Coming Soon**. One sent with a value is `422`, and nothing is changed.
    An empty, null or false one is ignored.

    We accept the order at once and it completes in the background. The
    service stays live meanwhile, and the `order.statusChanged` webhook says
    when it completes. Billing moves to the new price from the day it
    completes, pro-rated. A lower plan inside the contract term has an early
    termination charge when the change completes.

    Args:
        product_instance_ref (str):
        idempotency_key (str | Unset):
        body (PatchModifyProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchModifyProductResponse200]
     """


    kwargs = _get_kwargs(
        product_instance_ref=product_instance_ref,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    product_instance_ref: str,
    *,
    client: AuthenticatedClient,
    body: PatchModifyProductBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchModifyProductResponse200 | None:
    """ Submit a Modify Order to change the speed of an active NBN Product

     Submits a Modify order that changes the speed of one of your active NBN
    services. It is the same change as POST /data/services/{ref}/speed-change,
    under the same rules, answered as the carrier's ProductOrder.

    Limit: 30 per minute for the account (carrier write).

    Send as `productSku` one of the `bandwidthProductSku` values
    GET /data/services/{ref}/speed-change lists for the service. Any other
    value is `422`, and so is a service that offers no speed change, with the
    reason.

    The speed is the only attribute a Modify order changes today. The other
    Modify attributes are listed below as the carrier has them, each marked
    **Coming Soon**. One sent with a value is `422`, and nothing is changed.
    An empty, null or false one is ignored.

    We accept the order at once and it completes in the background. The
    service stays live meanwhile, and the `order.statusChanged` webhook says
    when it completes. Billing moves to the new price from the day it
    completes, pro-rated. A lower plan inside the contract term has an early
    termination charge when the change completes.

    Args:
        product_instance_ref (str):
        idempotency_key (str | Unset):
        body (PatchModifyProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchModifyProductResponse200
     """


    return sync_detailed(
        product_instance_ref=product_instance_ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    product_instance_ref: str,
    *,
    client: AuthenticatedClient,
    body: PatchModifyProductBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchModifyProductResponse200]:
    """ Submit a Modify Order to change the speed of an active NBN Product

     Submits a Modify order that changes the speed of one of your active NBN
    services. It is the same change as POST /data/services/{ref}/speed-change,
    under the same rules, answered as the carrier's ProductOrder.

    Limit: 30 per minute for the account (carrier write).

    Send as `productSku` one of the `bandwidthProductSku` values
    GET /data/services/{ref}/speed-change lists for the service. Any other
    value is `422`, and so is a service that offers no speed change, with the
    reason.

    The speed is the only attribute a Modify order changes today. The other
    Modify attributes are listed below as the carrier has them, each marked
    **Coming Soon**. One sent with a value is `422`, and nothing is changed.
    An empty, null or false one is ignored.

    We accept the order at once and it completes in the background. The
    service stays live meanwhile, and the `order.statusChanged` webhook says
    when it completes. Billing moves to the new price from the day it
    completes, pro-rated. A lower plan inside the contract term has an early
    termination charge when the change completes.

    Args:
        product_instance_ref (str):
        idempotency_key (str | Unset):
        body (PatchModifyProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchModifyProductResponse200]
     """


    kwargs = _get_kwargs(
        product_instance_ref=product_instance_ref,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    product_instance_ref: str,
    *,
    client: AuthenticatedClient,
    body: PatchModifyProductBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchModifyProductResponse200 | None:
    """ Submit a Modify Order to change the speed of an active NBN Product

     Submits a Modify order that changes the speed of one of your active NBN
    services. It is the same change as POST /data/services/{ref}/speed-change,
    under the same rules, answered as the carrier's ProductOrder.

    Limit: 30 per minute for the account (carrier write).

    Send as `productSku` one of the `bandwidthProductSku` values
    GET /data/services/{ref}/speed-change lists for the service. Any other
    value is `422`, and so is a service that offers no speed change, with the
    reason.

    The speed is the only attribute a Modify order changes today. The other
    Modify attributes are listed below as the carrier has them, each marked
    **Coming Soon**. One sent with a value is `422`, and nothing is changed.
    An empty, null or false one is ignored.

    We accept the order at once and it completes in the background. The
    service stays live meanwhile, and the `order.statusChanged` webhook says
    when it completes. Billing moves to the new price from the day it
    completes, pro-rated. A lower plan inside the contract term has an early
    termination charge when the change completes.

    Args:
        product_instance_ref (str):
        idempotency_key (str | Unset):
        body (PatchModifyProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchModifyProductResponse200
     """


    return (await asyncio_detailed(
        product_instance_ref=product_instance_ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
