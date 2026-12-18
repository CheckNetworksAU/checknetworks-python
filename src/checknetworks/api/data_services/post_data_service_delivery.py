from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_data_service_delivery_body import PostDataServiceDeliveryBody
from ...models.post_data_service_delivery_response_200 import PostDataServiceDeliveryResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    body: PostDataServiceDeliveryBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/services/{ref}/delivery".format(ref=quote(str(ref), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostDataServiceDeliveryResponse200 | None:
    if response.status_code == 200:
        response_200 = PostDataServiceDeliveryResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostDataServiceDeliveryResponse200]:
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
    body: PostDataServiceDeliveryBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataServiceDeliveryResponse200]:
    """ Change a Service's Delivery

     >**Required Scope(s):** data:update

    Moves a live service bought at layer 2 to the internet (`internet`) or
    to a handoff on one of your interconnects (`layer2`, with
    `interconnectId` and, on an interconnect with one tag per service, the
    `tag` you want). It is our own change: the carrier's service is not
    touched, and nothing is ordered from the carrier.

    **Not available yet:** a move into one of your private networks
    (`network`, with `networkId`). Private networks are not on sale yet;
    until they are, `to: network` is refused with `422` on `to`. A service
    that is already a site of a network can still be moved out of it.

    Send `dryRun: true` first to see what the move would do: `effects` says
    it in words, and `to` is where the service would be. Nothing changes.
    The move itself does exactly that.

    - **The service keeps its product and its price.** Leaving the internet
      releases its addresses; a Static IPv4 add-on stops on the day, with no
      refund of the period before, and a request for a dynamic public
      address that is still waiting is withdrawn. Moving back gives it a new
      CGNAT address, which you can change with
      `POST /data/services/{ref}/ipv4`.
    - **Its session on our network is dropped** when it leaves the internet,
      and the end user's equipment logs on again when it comes back.
    - **Our network applies a handoff or a network site** within a few
      minutes.
    - `service.deliveryChanged` is sent for each move, between the internet
      and a handoff too, and `privateNetwork.siteChanged` for a network it
      joins or leaves.

    A move to where the service already is changes nothing and answers
    `applied: false`.

    We refuse, with the reason and the field, a move of a service that:
      - **Is bought at layer 3**: the carrier delivers it.
      - **Is not live**, or **is not billing yet** (a handoff bills once its
        path is applied).
      - **Has no carrier ID** our RADIUS knows it by, for `internet`.
    And a move to:
      - **A tag your interconnect already uses** or reserves, or a tag on an
        interconnect that carries each service on the carrier's own tag.
      - **A network**, while private networks are not on sale (on `to`).
      - **A network that is full**, or an end user's network for another end
        user's service.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceDeliveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataServiceDeliveryResponse200]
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
    body: PostDataServiceDeliveryBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataServiceDeliveryResponse200 | None:
    """ Change a Service's Delivery

     >**Required Scope(s):** data:update

    Moves a live service bought at layer 2 to the internet (`internet`) or
    to a handoff on one of your interconnects (`layer2`, with
    `interconnectId` and, on an interconnect with one tag per service, the
    `tag` you want). It is our own change: the carrier's service is not
    touched, and nothing is ordered from the carrier.

    **Not available yet:** a move into one of your private networks
    (`network`, with `networkId`). Private networks are not on sale yet;
    until they are, `to: network` is refused with `422` on `to`. A service
    that is already a site of a network can still be moved out of it.

    Send `dryRun: true` first to see what the move would do: `effects` says
    it in words, and `to` is where the service would be. Nothing changes.
    The move itself does exactly that.

    - **The service keeps its product and its price.** Leaving the internet
      releases its addresses; a Static IPv4 add-on stops on the day, with no
      refund of the period before, and a request for a dynamic public
      address that is still waiting is withdrawn. Moving back gives it a new
      CGNAT address, which you can change with
      `POST /data/services/{ref}/ipv4`.
    - **Its session on our network is dropped** when it leaves the internet,
      and the end user's equipment logs on again when it comes back.
    - **Our network applies a handoff or a network site** within a few
      minutes.
    - `service.deliveryChanged` is sent for each move, between the internet
      and a handoff too, and `privateNetwork.siteChanged` for a network it
      joins or leaves.

    A move to where the service already is changes nothing and answers
    `applied: false`.

    We refuse, with the reason and the field, a move of a service that:
      - **Is bought at layer 3**: the carrier delivers it.
      - **Is not live**, or **is not billing yet** (a handoff bills once its
        path is applied).
      - **Has no carrier ID** our RADIUS knows it by, for `internet`.
    And a move to:
      - **A tag your interconnect already uses** or reserves, or a tag on an
        interconnect that carries each service on the carrier's own tag.
      - **A network**, while private networks are not on sale (on `to`).
      - **A network that is full**, or an end user's network for another end
        user's service.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceDeliveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataServiceDeliveryResponse200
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
    body: PostDataServiceDeliveryBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataServiceDeliveryResponse200]:
    """ Change a Service's Delivery

     >**Required Scope(s):** data:update

    Moves a live service bought at layer 2 to the internet (`internet`) or
    to a handoff on one of your interconnects (`layer2`, with
    `interconnectId` and, on an interconnect with one tag per service, the
    `tag` you want). It is our own change: the carrier's service is not
    touched, and nothing is ordered from the carrier.

    **Not available yet:** a move into one of your private networks
    (`network`, with `networkId`). Private networks are not on sale yet;
    until they are, `to: network` is refused with `422` on `to`. A service
    that is already a site of a network can still be moved out of it.

    Send `dryRun: true` first to see what the move would do: `effects` says
    it in words, and `to` is where the service would be. Nothing changes.
    The move itself does exactly that.

    - **The service keeps its product and its price.** Leaving the internet
      releases its addresses; a Static IPv4 add-on stops on the day, with no
      refund of the period before, and a request for a dynamic public
      address that is still waiting is withdrawn. Moving back gives it a new
      CGNAT address, which you can change with
      `POST /data/services/{ref}/ipv4`.
    - **Its session on our network is dropped** when it leaves the internet,
      and the end user's equipment logs on again when it comes back.
    - **Our network applies a handoff or a network site** within a few
      minutes.
    - `service.deliveryChanged` is sent for each move, between the internet
      and a handoff too, and `privateNetwork.siteChanged` for a network it
      joins or leaves.

    A move to where the service already is changes nothing and answers
    `applied: false`.

    We refuse, with the reason and the field, a move of a service that:
      - **Is bought at layer 3**: the carrier delivers it.
      - **Is not live**, or **is not billing yet** (a handoff bills once its
        path is applied).
      - **Has no carrier ID** our RADIUS knows it by, for `internet`.
    And a move to:
      - **A tag your interconnect already uses** or reserves, or a tag on an
        interconnect that carries each service on the carrier's own tag.
      - **A network**, while private networks are not on sale (on `to`).
      - **A network that is full**, or an end user's network for another end
        user's service.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceDeliveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataServiceDeliveryResponse200]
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
    body: PostDataServiceDeliveryBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataServiceDeliveryResponse200 | None:
    """ Change a Service's Delivery

     >**Required Scope(s):** data:update

    Moves a live service bought at layer 2 to the internet (`internet`) or
    to a handoff on one of your interconnects (`layer2`, with
    `interconnectId` and, on an interconnect with one tag per service, the
    `tag` you want). It is our own change: the carrier's service is not
    touched, and nothing is ordered from the carrier.

    **Not available yet:** a move into one of your private networks
    (`network`, with `networkId`). Private networks are not on sale yet;
    until they are, `to: network` is refused with `422` on `to`. A service
    that is already a site of a network can still be moved out of it.

    Send `dryRun: true` first to see what the move would do: `effects` says
    it in words, and `to` is where the service would be. Nothing changes.
    The move itself does exactly that.

    - **The service keeps its product and its price.** Leaving the internet
      releases its addresses; a Static IPv4 add-on stops on the day, with no
      refund of the period before, and a request for a dynamic public
      address that is still waiting is withdrawn. Moving back gives it a new
      CGNAT address, which you can change with
      `POST /data/services/{ref}/ipv4`.
    - **Its session on our network is dropped** when it leaves the internet,
      and the end user's equipment logs on again when it comes back.
    - **Our network applies a handoff or a network site** within a few
      minutes.
    - `service.deliveryChanged` is sent for each move, between the internet
      and a handoff too, and `privateNetwork.siteChanged` for a network it
      joins or leaves.

    A move to where the service already is changes nothing and answers
    `applied: false`.

    We refuse, with the reason and the field, a move of a service that:
      - **Is bought at layer 3**: the carrier delivers it.
      - **Is not live**, or **is not billing yet** (a handoff bills once its
        path is applied).
      - **Has no carrier ID** our RADIUS knows it by, for `internet`.
    And a move to:
      - **A tag your interconnect already uses** or reserves, or a tag on an
        interconnect that carries each service on the carrier's own tag.
      - **A network**, while private networks are not on sale (on `to`).
      - **A network that is full**, or an end user's network for another end
        user's service.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceDeliveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataServiceDeliveryResponse200
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
