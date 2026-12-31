from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.nwas_product_order_request import NwasProductOrderRequest
from ...models.post_product_orders_nwas_response_200 import PostProductOrdersNwasResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: NwasProductOrderRequest,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/nbn/orders/products/nwas",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostProductOrdersNwasResponse200 | None:
    if response.status_code == 200:
        response_200 = PostProductOrdersNwasResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostProductOrdersNwasResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: NwasProductOrderRequest,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostProductOrdersNwasResponse200]:
    """ Submit an Order to NBN for a NWAS Product

     Places an order with nbn for an NWAS product. NWAS products include
    Wireless and Fixed Wireless.

    Limit: 30 per minute for the account (carrier write).

    Run the Service Qualification API first. The Service Class, the NTDs at
    the premises and the UNI-D port status decide which fields the order
    needs.

    A successful submission answers "Acknowledged". Check the order's status
    on the Order Details.

    The order goes to nbn only once its provisioning request stands. Until
    then we hold it as a draft, "Acknowledged" with subState "Pending", and
    its `id` is its PND. Send the request with `POST /nbn/provisioning/order`
    (or `POST /data/provisioning/ipoe`, `pppoe` or `layer2`), naming the PND.
    That call places the order with nbn. An order still without a request
    after 7 days is cancelled.

    If nbn cannot accept the order as we sent it, the answer is still a
    success. The `state` is "PendingReview" and the order's PND is its `id`.
    The fault is ours, and we correct and resubmit the order. Poll the PND on
    the Order Details. A genuine refusal from nbn, such as informed consent not
    evidenced or no NTD capacity, is a 422 instead.

    To hear when the order is "Accepted", "Complete" or "Rejected", register a
    callback URL with the Callbacks API.

    ## Validation

    An order is one of four things.

    - A new install: `ntdId` "NEW" with a "Standard Install" `appointmentId`,
      and optionally an `installationWorkforce`.
    - A spare port on an installed NTD: send `ntdId`, and optionally
      `unidPortId`.
    - A Service Transfer: add `transferType`, `serviceRef`,
      `customerAuthorityDate`, `transferInformationGiven` and
      `transferAuthority`.
    - A Connect Outstanding: as a transfer, but without `serviceRef`, as the
      previous occupant's AVC is unknown. It needs `occupancyDocumentId`, the
      proof that your end user occupies the premises, and
      `occupancyConfirmed`.

    A transfer that moves to a different UNI-D Port without downtime adds
    `overlapPeriod` "4" and `fromPortId`.

    We check the order against the Service Qualification for the Location
    before we send it to nbn. A mistake comes straight back as a 422 with the
    reason, and no order is created at nbn. The reasons are the same as for the
    NFAS endpoint, plus:

     - `installation_workforce_not_allowed` the NTD is already installed
     - `installation_workforce_invalid` see the `installationWorkforce` field for the accepted values

    Args:
        idempotency_key (str | Unset):
        body (NwasProductOrderRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostProductOrdersNwasResponse200]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: NwasProductOrderRequest,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostProductOrdersNwasResponse200 | None:
    """ Submit an Order to NBN for a NWAS Product

     Places an order with nbn for an NWAS product. NWAS products include
    Wireless and Fixed Wireless.

    Limit: 30 per minute for the account (carrier write).

    Run the Service Qualification API first. The Service Class, the NTDs at
    the premises and the UNI-D port status decide which fields the order
    needs.

    A successful submission answers "Acknowledged". Check the order's status
    on the Order Details.

    The order goes to nbn only once its provisioning request stands. Until
    then we hold it as a draft, "Acknowledged" with subState "Pending", and
    its `id` is its PND. Send the request with `POST /nbn/provisioning/order`
    (or `POST /data/provisioning/ipoe`, `pppoe` or `layer2`), naming the PND.
    That call places the order with nbn. An order still without a request
    after 7 days is cancelled.

    If nbn cannot accept the order as we sent it, the answer is still a
    success. The `state` is "PendingReview" and the order's PND is its `id`.
    The fault is ours, and we correct and resubmit the order. Poll the PND on
    the Order Details. A genuine refusal from nbn, such as informed consent not
    evidenced or no NTD capacity, is a 422 instead.

    To hear when the order is "Accepted", "Complete" or "Rejected", register a
    callback URL with the Callbacks API.

    ## Validation

    An order is one of four things.

    - A new install: `ntdId` "NEW" with a "Standard Install" `appointmentId`,
      and optionally an `installationWorkforce`.
    - A spare port on an installed NTD: send `ntdId`, and optionally
      `unidPortId`.
    - A Service Transfer: add `transferType`, `serviceRef`,
      `customerAuthorityDate`, `transferInformationGiven` and
      `transferAuthority`.
    - A Connect Outstanding: as a transfer, but without `serviceRef`, as the
      previous occupant's AVC is unknown. It needs `occupancyDocumentId`, the
      proof that your end user occupies the premises, and
      `occupancyConfirmed`.

    A transfer that moves to a different UNI-D Port without downtime adds
    `overlapPeriod` "4" and `fromPortId`.

    We check the order against the Service Qualification for the Location
    before we send it to nbn. A mistake comes straight back as a 422 with the
    reason, and no order is created at nbn. The reasons are the same as for the
    NFAS endpoint, plus:

     - `installation_workforce_not_allowed` the NTD is already installed
     - `installation_workforce_invalid` see the `installationWorkforce` field for the accepted values

    Args:
        idempotency_key (str | Unset):
        body (NwasProductOrderRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostProductOrdersNwasResponse200
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: NwasProductOrderRequest,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostProductOrdersNwasResponse200]:
    """ Submit an Order to NBN for a NWAS Product

     Places an order with nbn for an NWAS product. NWAS products include
    Wireless and Fixed Wireless.

    Limit: 30 per minute for the account (carrier write).

    Run the Service Qualification API first. The Service Class, the NTDs at
    the premises and the UNI-D port status decide which fields the order
    needs.

    A successful submission answers "Acknowledged". Check the order's status
    on the Order Details.

    The order goes to nbn only once its provisioning request stands. Until
    then we hold it as a draft, "Acknowledged" with subState "Pending", and
    its `id` is its PND. Send the request with `POST /nbn/provisioning/order`
    (or `POST /data/provisioning/ipoe`, `pppoe` or `layer2`), naming the PND.
    That call places the order with nbn. An order still without a request
    after 7 days is cancelled.

    If nbn cannot accept the order as we sent it, the answer is still a
    success. The `state` is "PendingReview" and the order's PND is its `id`.
    The fault is ours, and we correct and resubmit the order. Poll the PND on
    the Order Details. A genuine refusal from nbn, such as informed consent not
    evidenced or no NTD capacity, is a 422 instead.

    To hear when the order is "Accepted", "Complete" or "Rejected", register a
    callback URL with the Callbacks API.

    ## Validation

    An order is one of four things.

    - A new install: `ntdId` "NEW" with a "Standard Install" `appointmentId`,
      and optionally an `installationWorkforce`.
    - A spare port on an installed NTD: send `ntdId`, and optionally
      `unidPortId`.
    - A Service Transfer: add `transferType`, `serviceRef`,
      `customerAuthorityDate`, `transferInformationGiven` and
      `transferAuthority`.
    - A Connect Outstanding: as a transfer, but without `serviceRef`, as the
      previous occupant's AVC is unknown. It needs `occupancyDocumentId`, the
      proof that your end user occupies the premises, and
      `occupancyConfirmed`.

    A transfer that moves to a different UNI-D Port without downtime adds
    `overlapPeriod` "4" and `fromPortId`.

    We check the order against the Service Qualification for the Location
    before we send it to nbn. A mistake comes straight back as a 422 with the
    reason, and no order is created at nbn. The reasons are the same as for the
    NFAS endpoint, plus:

     - `installation_workforce_not_allowed` the NTD is already installed
     - `installation_workforce_invalid` see the `installationWorkforce` field for the accepted values

    Args:
        idempotency_key (str | Unset):
        body (NwasProductOrderRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostProductOrdersNwasResponse200]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: NwasProductOrderRequest,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostProductOrdersNwasResponse200 | None:
    """ Submit an Order to NBN for a NWAS Product

     Places an order with nbn for an NWAS product. NWAS products include
    Wireless and Fixed Wireless.

    Limit: 30 per minute for the account (carrier write).

    Run the Service Qualification API first. The Service Class, the NTDs at
    the premises and the UNI-D port status decide which fields the order
    needs.

    A successful submission answers "Acknowledged". Check the order's status
    on the Order Details.

    The order goes to nbn only once its provisioning request stands. Until
    then we hold it as a draft, "Acknowledged" with subState "Pending", and
    its `id` is its PND. Send the request with `POST /nbn/provisioning/order`
    (or `POST /data/provisioning/ipoe`, `pppoe` or `layer2`), naming the PND.
    That call places the order with nbn. An order still without a request
    after 7 days is cancelled.

    If nbn cannot accept the order as we sent it, the answer is still a
    success. The `state` is "PendingReview" and the order's PND is its `id`.
    The fault is ours, and we correct and resubmit the order. Poll the PND on
    the Order Details. A genuine refusal from nbn, such as informed consent not
    evidenced or no NTD capacity, is a 422 instead.

    To hear when the order is "Accepted", "Complete" or "Rejected", register a
    callback URL with the Callbacks API.

    ## Validation

    An order is one of four things.

    - A new install: `ntdId` "NEW" with a "Standard Install" `appointmentId`,
      and optionally an `installationWorkforce`.
    - A spare port on an installed NTD: send `ntdId`, and optionally
      `unidPortId`.
    - A Service Transfer: add `transferType`, `serviceRef`,
      `customerAuthorityDate`, `transferInformationGiven` and
      `transferAuthority`.
    - A Connect Outstanding: as a transfer, but without `serviceRef`, as the
      previous occupant's AVC is unknown. It needs `occupancyDocumentId`, the
      proof that your end user occupies the premises, and
      `occupancyConfirmed`.

    A transfer that moves to a different UNI-D Port without downtime adds
    `overlapPeriod` "4" and `fromPortId`.

    We check the order against the Service Qualification for the Location
    before we send it to nbn. A mistake comes straight back as a 422 with the
    reason, and no order is created at nbn. The reasons are the same as for the
    NFAS endpoint, plus:

     - `installation_workforce_not_allowed` the NTD is already installed
     - `installation_workforce_invalid` see the `installationWorkforce` field for the accepted values

    Args:
        idempotency_key (str | Unset):
        body (NwasProductOrderRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostProductOrdersNwasResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
