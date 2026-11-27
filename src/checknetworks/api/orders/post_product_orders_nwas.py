from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_product_orders_nwas_body import PostProductOrdersNwasBody
from ...models.post_product_orders_nwas_response_200 import PostProductOrdersNwasResponse200
from typing import cast



def _get_kwargs(
    *,
    body: PostProductOrdersNwasBody,
    idempotency_key: str,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/nbn/orders/products/nwas",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PostProductOrdersNwasResponse200 | None:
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PostProductOrdersNwasResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostProductOrdersNwasBody,
    idempotency_key: str,

) -> Response[Error | PostProductOrdersNwasResponse200]:
    """ Submit an Order to NBN for a NWAS Product

     NWAS Products include: Wireless and Fixed Wireless

    Limit: 30 per minute for the account (carrier write).


    A successful submission will result in an "Acknowledged" response.
    The order status can be checked when viewing the Order Details.

    If nbn cannot accept an order as Check Networks sent it, the answer is
    still a success, with `state` "PendingReview" and the order's PND as its
    `id`: the fault is ours, and Check Networks will correct and resubmit it.
    Poll the PND on the Order Details. A genuine refusal from nbn, such as
    informed consent not evidenced or no NTD capacity, is a 422 instead.

    Use the Callbacks API to register a callback URL for receiving
    notifications when the order is "Accepted", "Complete" or "Rejected".

    Use the Service Qualification API first — the Service Class, the NTDs at
    the premises and the UNI-D port status determine which fields this order
    needs.


    VALIDATION>

    An order is one of four things: a new install (`ntdId` "NEW" with a
    "Standard Install" `appointmentId`, and optionally an
    `installationWorkforce`), taking a spare port on an installed NTD
    (`ntdId` and optionally `unidPortId`), a Service Transfer (adding
    `transferType`, `serviceRef` and `customerAuthorityDate`), or a Connect
    Outstanding (as a transfer, but without `serviceRef` — the previous
    occupant's AVC is unknown). A transfer moving to a different UNI-D
    Port without downtime adds `overlapPeriod` "4" and `fromPortId`.

    Orders are checked against the Service Qualification for the Location
    before they are sent to nbn, so a mistake comes straight back as a 422
    with the reason — no order is created at nbn when an error is found in
    pre-validation. The reasons are the same
    set as the NFAS endpoint, plus:

     - `installation_workforce_not_allowed` the NTD is already installed
     - `installation_workforce_invalid` see the `installationWorkforce` field for the accepted values

    Args:
        idempotency_key (str):
        body (PostProductOrdersNwasBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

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
    body: PostProductOrdersNwasBody,
    idempotency_key: str,

) -> Error | PostProductOrdersNwasResponse200 | None:
    """ Submit an Order to NBN for a NWAS Product

     NWAS Products include: Wireless and Fixed Wireless

    Limit: 30 per minute for the account (carrier write).


    A successful submission will result in an "Acknowledged" response.
    The order status can be checked when viewing the Order Details.

    If nbn cannot accept an order as Check Networks sent it, the answer is
    still a success, with `state` "PendingReview" and the order's PND as its
    `id`: the fault is ours, and Check Networks will correct and resubmit it.
    Poll the PND on the Order Details. A genuine refusal from nbn, such as
    informed consent not evidenced or no NTD capacity, is a 422 instead.

    Use the Callbacks API to register a callback URL for receiving
    notifications when the order is "Accepted", "Complete" or "Rejected".

    Use the Service Qualification API first — the Service Class, the NTDs at
    the premises and the UNI-D port status determine which fields this order
    needs.


    VALIDATION>

    An order is one of four things: a new install (`ntdId` "NEW" with a
    "Standard Install" `appointmentId`, and optionally an
    `installationWorkforce`), taking a spare port on an installed NTD
    (`ntdId` and optionally `unidPortId`), a Service Transfer (adding
    `transferType`, `serviceRef` and `customerAuthorityDate`), or a Connect
    Outstanding (as a transfer, but without `serviceRef` — the previous
    occupant's AVC is unknown). A transfer moving to a different UNI-D
    Port without downtime adds `overlapPeriod` "4" and `fromPortId`.

    Orders are checked against the Service Qualification for the Location
    before they are sent to nbn, so a mistake comes straight back as a 422
    with the reason — no order is created at nbn when an error is found in
    pre-validation. The reasons are the same
    set as the NFAS endpoint, plus:

     - `installation_workforce_not_allowed` the NTD is already installed
     - `installation_workforce_invalid` see the `installationWorkforce` field for the accepted values

    Args:
        idempotency_key (str):
        body (PostProductOrdersNwasBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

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
    body: PostProductOrdersNwasBody,
    idempotency_key: str,

) -> Response[Error | PostProductOrdersNwasResponse200]:
    """ Submit an Order to NBN for a NWAS Product

     NWAS Products include: Wireless and Fixed Wireless

    Limit: 30 per minute for the account (carrier write).


    A successful submission will result in an "Acknowledged" response.
    The order status can be checked when viewing the Order Details.

    If nbn cannot accept an order as Check Networks sent it, the answer is
    still a success, with `state` "PendingReview" and the order's PND as its
    `id`: the fault is ours, and Check Networks will correct and resubmit it.
    Poll the PND on the Order Details. A genuine refusal from nbn, such as
    informed consent not evidenced or no NTD capacity, is a 422 instead.

    Use the Callbacks API to register a callback URL for receiving
    notifications when the order is "Accepted", "Complete" or "Rejected".

    Use the Service Qualification API first — the Service Class, the NTDs at
    the premises and the UNI-D port status determine which fields this order
    needs.


    VALIDATION>

    An order is one of four things: a new install (`ntdId` "NEW" with a
    "Standard Install" `appointmentId`, and optionally an
    `installationWorkforce`), taking a spare port on an installed NTD
    (`ntdId` and optionally `unidPortId`), a Service Transfer (adding
    `transferType`, `serviceRef` and `customerAuthorityDate`), or a Connect
    Outstanding (as a transfer, but without `serviceRef` — the previous
    occupant's AVC is unknown). A transfer moving to a different UNI-D
    Port without downtime adds `overlapPeriod` "4" and `fromPortId`.

    Orders are checked against the Service Qualification for the Location
    before they are sent to nbn, so a mistake comes straight back as a 422
    with the reason — no order is created at nbn when an error is found in
    pre-validation. The reasons are the same
    set as the NFAS endpoint, plus:

     - `installation_workforce_not_allowed` the NTD is already installed
     - `installation_workforce_invalid` see the `installationWorkforce` field for the accepted values

    Args:
        idempotency_key (str):
        body (PostProductOrdersNwasBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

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
    body: PostProductOrdersNwasBody,
    idempotency_key: str,

) -> Error | PostProductOrdersNwasResponse200 | None:
    """ Submit an Order to NBN for a NWAS Product

     NWAS Products include: Wireless and Fixed Wireless

    Limit: 30 per minute for the account (carrier write).


    A successful submission will result in an "Acknowledged" response.
    The order status can be checked when viewing the Order Details.

    If nbn cannot accept an order as Check Networks sent it, the answer is
    still a success, with `state` "PendingReview" and the order's PND as its
    `id`: the fault is ours, and Check Networks will correct and resubmit it.
    Poll the PND on the Order Details. A genuine refusal from nbn, such as
    informed consent not evidenced or no NTD capacity, is a 422 instead.

    Use the Callbacks API to register a callback URL for receiving
    notifications when the order is "Accepted", "Complete" or "Rejected".

    Use the Service Qualification API first — the Service Class, the NTDs at
    the premises and the UNI-D port status determine which fields this order
    needs.


    VALIDATION>

    An order is one of four things: a new install (`ntdId` "NEW" with a
    "Standard Install" `appointmentId`, and optionally an
    `installationWorkforce`), taking a spare port on an installed NTD
    (`ntdId` and optionally `unidPortId`), a Service Transfer (adding
    `transferType`, `serviceRef` and `customerAuthorityDate`), or a Connect
    Outstanding (as a transfer, but without `serviceRef` — the previous
    occupant's AVC is unknown). A transfer moving to a different UNI-D
    Port without downtime adds `overlapPeriod` "4" and `fromPortId`.

    Orders are checked against the Service Qualification for the Location
    before they are sent to nbn, so a mistake comes straight back as a 422
    with the reason — no order is created at nbn when an error is found in
    pre-validation. The reasons are the same
    set as the NFAS endpoint, plus:

     - `installation_workforce_not_allowed` the NTD is already installed
     - `installation_workforce_invalid` see the `installationWorkforce` field for the accepted values

    Args:
        idempotency_key (str):
        body (PostProductOrdersNwasBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostProductOrdersNwasResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
