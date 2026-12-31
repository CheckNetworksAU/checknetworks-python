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
from ...models.opticomm_product_order_create import OpticommProductOrderCreate
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: OpticommProductOrderCreate,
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
        "url": "/opticomm/productOrders",
        "params": params,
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
        def _parse_response_400(data: object) -> Error | OpticommCarrierError:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_400_type_0 = Error.from_dict(data)



                return response_400_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_400_type_1 = OpticommCarrierError.from_dict(data)



            return response_400_type_1

        response_400 = _parse_response_400(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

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
    *,
    client: AuthenticatedClient,
    body: OpticommProductOrderCreate,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | Error | OpticommCarrierError | OpticommProductOrder]:
    """ Create Product Order

     >**Required Scope(s):** data:create (a Modify also requires data:update, a Disconnect data:delete)

    Limit: 30 per minute for the account (carrier write).

    Submits an order of type Connect, Modify or Disconnect. One endpoint
    takes all three, with the carrier's own semantics. Use the Service
    Qualification read first. It confirms serviceability, whether an
    installation appointment is required, and which Bandwidth Products (and
    NTD ports) you can select. A live qualification also runs at submission
    and refuses an order the carrier would reject.

    A Disconnect of a service still in its contract term is charged early
    termination. To see the charge before you place it, GET
    /data/services/{ref}/disconnect-quote. `endUserRequested` applies to a
    Disconnect only.

    The call returns `200` with the carrier's accepted `ProductOrder`, as
    the carrier does. If the carrier rejects the order, we pass on the
    carrier's own error object at the carrier's status code.

    A Connect goes to Opticomm only once its provisioning request stands.
    Until then we hold it as a draft: the answer is "Acknowledged" with
    subState "Pending", and its `id` is its PND, which `GET
    /opticomm/productOrders/{Id}` reads. Send the request with `POST
    /opticomm/provisioning/order` (or `POST /data/provisioning/ipoe`,
    `pppoe` or `layer2`), naming the PND. That call places the order with
    Opticomm. An order still without a request after 7 days is cancelled.

    Args:
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):
        body (OpticommProductOrderCreate): The Opticomm `ProductOrder` create body, as the
            carrier's own API takes it. An integration built against npis-product-order submits the
            same document here. We set the carrier account fields ourselves. They are
            `billingAccount`, `accessSeekerContact`, `productOffering`, `relatedParty`, and
            interconnect identifiers such as `ovcId`. A request carrying any of them is rejected with
            `400`. We never silently override them. `externalId` is your reference. We present our own
            reference to the carrier.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Error | OpticommCarrierError | OpticommProductOrder]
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
    body: OpticommProductOrderCreate,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | Error | OpticommCarrierError | OpticommProductOrder | None:
    """ Create Product Order

     >**Required Scope(s):** data:create (a Modify also requires data:update, a Disconnect data:delete)

    Limit: 30 per minute for the account (carrier write).

    Submits an order of type Connect, Modify or Disconnect. One endpoint
    takes all three, with the carrier's own semantics. Use the Service
    Qualification read first. It confirms serviceability, whether an
    installation appointment is required, and which Bandwidth Products (and
    NTD ports) you can select. A live qualification also runs at submission
    and refuses an order the carrier would reject.

    A Disconnect of a service still in its contract term is charged early
    termination. To see the charge before you place it, GET
    /data/services/{ref}/disconnect-quote. `endUserRequested` applies to a
    Disconnect only.

    The call returns `200` with the carrier's accepted `ProductOrder`, as
    the carrier does. If the carrier rejects the order, we pass on the
    carrier's own error object at the carrier's status code.

    A Connect goes to Opticomm only once its provisioning request stands.
    Until then we hold it as a draft: the answer is "Acknowledged" with
    subState "Pending", and its `id` is its PND, which `GET
    /opticomm/productOrders/{Id}` reads. Send the request with `POST
    /opticomm/provisioning/order` (or `POST /data/provisioning/ipoe`,
    `pppoe` or `layer2`), naming the PND. That call places the order with
    Opticomm. An order still without a request after 7 days is cancelled.

    Args:
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):
        body (OpticommProductOrderCreate): The Opticomm `ProductOrder` create body, as the
            carrier's own API takes it. An integration built against npis-product-order submits the
            same document here. We set the carrier account fields ourselves. They are
            `billingAccount`, `accessSeekerContact`, `productOffering`, `relatedParty`, and
            interconnect identifiers such as `ovcId`. A request carrying any of them is rejected with
            `400`. We never silently override them. `externalId` is your reference. We present our own
            reference to the carrier.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Error | OpticommCarrierError | OpticommProductOrder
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
    body: OpticommProductOrderCreate,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | Error | OpticommCarrierError | OpticommProductOrder]:
    """ Create Product Order

     >**Required Scope(s):** data:create (a Modify also requires data:update, a Disconnect data:delete)

    Limit: 30 per minute for the account (carrier write).

    Submits an order of type Connect, Modify or Disconnect. One endpoint
    takes all three, with the carrier's own semantics. Use the Service
    Qualification read first. It confirms serviceability, whether an
    installation appointment is required, and which Bandwidth Products (and
    NTD ports) you can select. A live qualification also runs at submission
    and refuses an order the carrier would reject.

    A Disconnect of a service still in its contract term is charged early
    termination. To see the charge before you place it, GET
    /data/services/{ref}/disconnect-quote. `endUserRequested` applies to a
    Disconnect only.

    The call returns `200` with the carrier's accepted `ProductOrder`, as
    the carrier does. If the carrier rejects the order, we pass on the
    carrier's own error object at the carrier's status code.

    A Connect goes to Opticomm only once its provisioning request stands.
    Until then we hold it as a draft: the answer is "Acknowledged" with
    subState "Pending", and its `id` is its PND, which `GET
    /opticomm/productOrders/{Id}` reads. Send the request with `POST
    /opticomm/provisioning/order` (or `POST /data/provisioning/ipoe`,
    `pppoe` or `layer2`), naming the PND. That call places the order with
    Opticomm. An order still without a request after 7 days is cancelled.

    Args:
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):
        body (OpticommProductOrderCreate): The Opticomm `ProductOrder` create body, as the
            carrier's own API takes it. An integration built against npis-product-order submits the
            same document here. We set the carrier account fields ourselves. They are
            `billingAccount`, `accessSeekerContact`, `productOffering`, `relatedParty`, and
            interconnect identifiers such as `ovcId`. A request carrying any of them is rejected with
            `400`. We never silently override them. `externalId` is your reference. We present our own
            reference to the carrier.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Error | OpticommCarrierError | OpticommProductOrder]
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
    body: OpticommProductOrderCreate,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | Error | OpticommCarrierError | OpticommProductOrder | None:
    """ Create Product Order

     >**Required Scope(s):** data:create (a Modify also requires data:update, a Disconnect data:delete)

    Limit: 30 per minute for the account (carrier write).

    Submits an order of type Connect, Modify or Disconnect. One endpoint
    takes all three, with the carrier's own semantics. Use the Service
    Qualification read first. It confirms serviceability, whether an
    installation appointment is required, and which Bandwidth Products (and
    NTD ports) you can select. A live qualification also runs at submission
    and refuses an order the carrier would reject.

    A Disconnect of a service still in its contract term is charged early
    termination. To see the charge before you place it, GET
    /data/services/{ref}/disconnect-quote. `endUserRequested` applies to a
    Disconnect only.

    The call returns `200` with the carrier's accepted `ProductOrder`, as
    the carrier does. If the carrier rejects the order, we pass on the
    carrier's own error object at the carrier's status code.

    A Connect goes to Opticomm only once its provisioning request stands.
    Until then we hold it as a draft: the answer is "Acknowledged" with
    subState "Pending", and its `id` is its PND, which `GET
    /opticomm/productOrders/{Id}` reads. Send the request with `POST
    /opticomm/provisioning/order` (or `POST /data/provisioning/ipoe`,
    `pppoe` or `layer2`), naming the PND. That call places the order with
    Opticomm. An order still without a request after 7 days is cancelled.

    Args:
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):
        body (OpticommProductOrderCreate): The Opticomm `ProductOrder` create body, as the
            carrier's own API takes it. An integration built against npis-product-order submits the
            same document here. We set the carrier account fields ourselves. They are
            `billingAccount`, `accessSeekerContact`, `productOffering`, `relatedParty`, and
            interconnect identifiers such as `ovcId`. A request carrying any of them is rejected with
            `400`. We never silently override them. `externalId` is your reference. We present our own
            reference to the carrier.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Error | OpticommCarrierError | OpticommProductOrder
     """


    return (await asyncio_detailed(
        client=client,
body=body,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
idempotency_key=idempotency_key,

    )).parsed
