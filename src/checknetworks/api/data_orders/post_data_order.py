from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.data_order_create import DataOrderCreate
from ...models.error import Error
from ...models.post_data_order_response_200 import PostDataOrderResponse200
from ...models.post_data_order_response_201 import PostDataOrderResponse201
from typing import cast



def _get_kwargs(
    *,
    body: DataOrderCreate,
    idempotency_key: str,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/orders",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PostDataOrderResponse200 | PostDataOrderResponse201 | None:
    if response.status_code == 200:
        response_200 = PostDataOrderResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 201:
        response_201 = PostDataOrderResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PostDataOrderResponse200 | PostDataOrderResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: DataOrderCreate,
    idempotency_key: str,

) -> Response[Error | PostDataOrderResponse200 | PostDataOrderResponse201]:
    """ Place an Order

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    One Connect order for every data network and technology, so you need
    no separate endpoint for each. The location picks the order: an NBN
    Location ID is placed as an NFAS (Fibre), NWAS (Fixed Wireless), NHAS
    (HFC) or NCAS (FTTB, FTTN, FTTC) order by its access technology, and an
    Opticomm Property ID as an Opticomm order. Satellite and Enterprise
    Ethernet are not ordered here.

    Take the plan and the resource from the Service Qualification
    (GET /data/sq/{locId}). The order takes what the portal's order page
    takes: the end user it is for, its add-ons, the restoration SLA, a
    static IPv4 address and IPv6, a new or additional install, and a
    transfer. NTD delivery and the other options of each network are on the
    network's own order endpoints under /nbn and /opticomm.

    The order is checked against the Service Qualification before it is sent,
    so a mistake comes back as a 422 with the reason and no order is placed.
    A 201 means the order is accepted; follow it with GET
    /data/orders/{orderId}.

    An order that needs something only you can give is accepted and waits on
    our side, with nothing sent to the carrier: a technician appointment
    (`order.appointmentRequired`), or, where every port on the NTD is in use,
    a new NTD or a port to take over (`order.ntdFull`). Its `actionRequired`
    says what it needs and its ID is a PND. Answer it with PATCH
    /data/orders/{orderId}; one still waiting after 7 days is cancelled.

    With `bundleId`, the order is checked the same way and joins that bundle
    as a draft instead (see `POST /bundles`): nothing is sent until the
    bundle is submitted. The answer is the bundle item, with the bundle at
    `Location`; a retry with the same `orderReference` is that item again.

    Args:
        idempotency_key (str):
        body (DataOrderCreate): A Connect order for any data network. Take each value from the
            Service Qualification for the location (GET /data/sq/{locId}).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataOrderResponse200 | PostDataOrderResponse201]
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
    body: DataOrderCreate,
    idempotency_key: str,

) -> Error | PostDataOrderResponse200 | PostDataOrderResponse201 | None:
    """ Place an Order

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    One Connect order for every data network and technology, so you need
    no separate endpoint for each. The location picks the order: an NBN
    Location ID is placed as an NFAS (Fibre), NWAS (Fixed Wireless), NHAS
    (HFC) or NCAS (FTTB, FTTN, FTTC) order by its access technology, and an
    Opticomm Property ID as an Opticomm order. Satellite and Enterprise
    Ethernet are not ordered here.

    Take the plan and the resource from the Service Qualification
    (GET /data/sq/{locId}). The order takes what the portal's order page
    takes: the end user it is for, its add-ons, the restoration SLA, a
    static IPv4 address and IPv6, a new or additional install, and a
    transfer. NTD delivery and the other options of each network are on the
    network's own order endpoints under /nbn and /opticomm.

    The order is checked against the Service Qualification before it is sent,
    so a mistake comes back as a 422 with the reason and no order is placed.
    A 201 means the order is accepted; follow it with GET
    /data/orders/{orderId}.

    An order that needs something only you can give is accepted and waits on
    our side, with nothing sent to the carrier: a technician appointment
    (`order.appointmentRequired`), or, where every port on the NTD is in use,
    a new NTD or a port to take over (`order.ntdFull`). Its `actionRequired`
    says what it needs and its ID is a PND. Answer it with PATCH
    /data/orders/{orderId}; one still waiting after 7 days is cancelled.

    With `bundleId`, the order is checked the same way and joins that bundle
    as a draft instead (see `POST /bundles`): nothing is sent until the
    bundle is submitted. The answer is the bundle item, with the bundle at
    `Location`; a retry with the same `orderReference` is that item again.

    Args:
        idempotency_key (str):
        body (DataOrderCreate): A Connect order for any data network. Take each value from the
            Service Qualification for the location (GET /data/sq/{locId}).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataOrderResponse200 | PostDataOrderResponse201
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: DataOrderCreate,
    idempotency_key: str,

) -> Response[Error | PostDataOrderResponse200 | PostDataOrderResponse201]:
    """ Place an Order

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    One Connect order for every data network and technology, so you need
    no separate endpoint for each. The location picks the order: an NBN
    Location ID is placed as an NFAS (Fibre), NWAS (Fixed Wireless), NHAS
    (HFC) or NCAS (FTTB, FTTN, FTTC) order by its access technology, and an
    Opticomm Property ID as an Opticomm order. Satellite and Enterprise
    Ethernet are not ordered here.

    Take the plan and the resource from the Service Qualification
    (GET /data/sq/{locId}). The order takes what the portal's order page
    takes: the end user it is for, its add-ons, the restoration SLA, a
    static IPv4 address and IPv6, a new or additional install, and a
    transfer. NTD delivery and the other options of each network are on the
    network's own order endpoints under /nbn and /opticomm.

    The order is checked against the Service Qualification before it is sent,
    so a mistake comes back as a 422 with the reason and no order is placed.
    A 201 means the order is accepted; follow it with GET
    /data/orders/{orderId}.

    An order that needs something only you can give is accepted and waits on
    our side, with nothing sent to the carrier: a technician appointment
    (`order.appointmentRequired`), or, where every port on the NTD is in use,
    a new NTD or a port to take over (`order.ntdFull`). Its `actionRequired`
    says what it needs and its ID is a PND. Answer it with PATCH
    /data/orders/{orderId}; one still waiting after 7 days is cancelled.

    With `bundleId`, the order is checked the same way and joins that bundle
    as a draft instead (see `POST /bundles`): nothing is sent until the
    bundle is submitted. The answer is the bundle item, with the bundle at
    `Location`; a retry with the same `orderReference` is that item again.

    Args:
        idempotency_key (str):
        body (DataOrderCreate): A Connect order for any data network. Take each value from the
            Service Qualification for the location (GET /data/sq/{locId}).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataOrderResponse200 | PostDataOrderResponse201]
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
    body: DataOrderCreate,
    idempotency_key: str,

) -> Error | PostDataOrderResponse200 | PostDataOrderResponse201 | None:
    """ Place an Order

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    One Connect order for every data network and technology, so you need
    no separate endpoint for each. The location picks the order: an NBN
    Location ID is placed as an NFAS (Fibre), NWAS (Fixed Wireless), NHAS
    (HFC) or NCAS (FTTB, FTTN, FTTC) order by its access technology, and an
    Opticomm Property ID as an Opticomm order. Satellite and Enterprise
    Ethernet are not ordered here.

    Take the plan and the resource from the Service Qualification
    (GET /data/sq/{locId}). The order takes what the portal's order page
    takes: the end user it is for, its add-ons, the restoration SLA, a
    static IPv4 address and IPv6, a new or additional install, and a
    transfer. NTD delivery and the other options of each network are on the
    network's own order endpoints under /nbn and /opticomm.

    The order is checked against the Service Qualification before it is sent,
    so a mistake comes back as a 422 with the reason and no order is placed.
    A 201 means the order is accepted; follow it with GET
    /data/orders/{orderId}.

    An order that needs something only you can give is accepted and waits on
    our side, with nothing sent to the carrier: a technician appointment
    (`order.appointmentRequired`), or, where every port on the NTD is in use,
    a new NTD or a port to take over (`order.ntdFull`). Its `actionRequired`
    says what it needs and its ID is a PND. Answer it with PATCH
    /data/orders/{orderId}; one still waiting after 7 days is cancelled.

    With `bundleId`, the order is checked the same way and joins that bundle
    as a draft instead (see `POST /bundles`): nothing is sent until the
    bundle is submitted. The answer is the bundle item, with the bundle at
    `Location`; a retry with the same `orderReference` is that item again.

    Args:
        idempotency_key (str):
        body (DataOrderCreate): A Connect order for any data network. Take each value from the
            Service Qualification for the location (GET /data/sq/{locId}).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataOrderResponse200 | PostDataOrderResponse201
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
