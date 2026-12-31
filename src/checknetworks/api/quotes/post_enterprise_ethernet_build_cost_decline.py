from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_enterprise_ethernet_build_cost_decline_response_200 import PostEnterpriseEthernetBuildCostDeclineResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    order_id: UUID,
    approval_id: UUID,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/nbn/enterprise-ethernet/orders/{order_id}/build-cost-approvals/{approval_id}/decline".format(order_id=quote(str(order_id), safe=""),approval_id=quote(str(approval_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostEnterpriseEthernetBuildCostDeclineResponse200 | None:
    if response.status_code == 200:
        response_200 = PostEnterpriseEthernetBuildCostDeclineResponse200.from_dict(response.json())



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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostEnterpriseEthernetBuildCostDeclineResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    order_id: UUID,
    approval_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostEnterpriseEthernetBuildCostDeclineResponse200]:
    """ Decline a revised build cost

     >**Required Scope(s):** data:create

    Refuses the higher fibre build cost NBN asks after assessing the
    premises. **This cancels the order, and can't be undone.** The order is
    `cancelled` within about a minute, with an `order.statusChanged`, and you
    are not charged the build cost: one already charged is taken back, or
    credited if it is on an invoice.

    Answers the order, whose `buildCostApproval` is `Declined`. Declining it
    again answers the same. One already approved or withdrawn, or past its
    `respondBy`, is `409`. Another account's order answers `404`, as a
    missing one does.

    Args:
        order_id (UUID):
        approval_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostEnterpriseEthernetBuildCostDeclineResponse200]
     """


    kwargs = _get_kwargs(
        order_id=order_id,
approval_id=approval_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    order_id: UUID,
    approval_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostEnterpriseEthernetBuildCostDeclineResponse200 | None:
    """ Decline a revised build cost

     >**Required Scope(s):** data:create

    Refuses the higher fibre build cost NBN asks after assessing the
    premises. **This cancels the order, and can't be undone.** The order is
    `cancelled` within about a minute, with an `order.statusChanged`, and you
    are not charged the build cost: one already charged is taken back, or
    credited if it is on an invoice.

    Answers the order, whose `buildCostApproval` is `Declined`. Declining it
    again answers the same. One already approved or withdrawn, or past its
    `respondBy`, is `409`. Another account's order answers `404`, as a
    missing one does.

    Args:
        order_id (UUID):
        approval_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostEnterpriseEthernetBuildCostDeclineResponse200
     """


    return sync_detailed(
        order_id=order_id,
approval_id=approval_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    order_id: UUID,
    approval_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostEnterpriseEthernetBuildCostDeclineResponse200]:
    """ Decline a revised build cost

     >**Required Scope(s):** data:create

    Refuses the higher fibre build cost NBN asks after assessing the
    premises. **This cancels the order, and can't be undone.** The order is
    `cancelled` within about a minute, with an `order.statusChanged`, and you
    are not charged the build cost: one already charged is taken back, or
    credited if it is on an invoice.

    Answers the order, whose `buildCostApproval` is `Declined`. Declining it
    again answers the same. One already approved or withdrawn, or past its
    `respondBy`, is `409`. Another account's order answers `404`, as a
    missing one does.

    Args:
        order_id (UUID):
        approval_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostEnterpriseEthernetBuildCostDeclineResponse200]
     """


    kwargs = _get_kwargs(
        order_id=order_id,
approval_id=approval_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    order_id: UUID,
    approval_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostEnterpriseEthernetBuildCostDeclineResponse200 | None:
    """ Decline a revised build cost

     >**Required Scope(s):** data:create

    Refuses the higher fibre build cost NBN asks after assessing the
    premises. **This cancels the order, and can't be undone.** The order is
    `cancelled` within about a minute, with an `order.statusChanged`, and you
    are not charged the build cost: one already charged is taken back, or
    credited if it is on an invoice.

    Answers the order, whose `buildCostApproval` is `Declined`. Declining it
    again answers the same. One already approved or withdrawn, or past its
    `respondBy`, is `409`. Another account's order answers `404`, as a
    missing one does.

    Args:
        order_id (UUID):
        approval_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostEnterpriseEthernetBuildCostDeclineResponse200
     """


    return (await asyncio_detailed(
        order_id=order_id,
approval_id=approval_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
