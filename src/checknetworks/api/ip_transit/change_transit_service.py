from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.change_transit_service_body import ChangeTransitServiceBody
from ...models.change_transit_service_response_200 import ChangeTransitServiceResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    service_number: str,
    *,
    body: ChangeTransitServiceBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/transit/services/{service_number}/change".format(service_number=quote(str(service_number), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ChangeTransitServiceResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = ChangeTransitServiceResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[ChangeTransitServiceResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    service_number: str,
    *,
    client: AuthenticatedClient,
    body: ChangeTransitServiceBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[ChangeTransitServiceResponse200 | Error]:
    """ Raise the Commit or Burst

     >**Required Scope(s):** transit:update

    Raises a live service's committed rate, switches burst on, or raises its
    burst limit, as the portal's **Change Commit or Burst**. Several at once.
    Send `dryRun: true` first: the answer is the quote, what the change will
    bill, and nothing changes. Send it again without `dryRun` to make it: the
    answer is the service, and `service.changed` is sent.

    Increases only. A lower commit or burst limit, burst switched off, or a
    different `portSpeedMbps` is a `422` on that field with the reason:
    contact support for those. So is a commit above the delivery option's
    capacity, the port's speed or your account's transit ceiling, and burst
    on a delivery option that does not burst. A service that is not live is
    a `409`. If the change cannot be made just now, the answer is `503` and
    nothing has changed.

    The new charge starts today: the commit is billed at the new rate from
    today, pro rata, and your minimum term carries on as it is.

    Args:
        service_number (str):
        idempotency_key (str | Unset):
        body (ChangeTransitServiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChangeTransitServiceResponse200 | Error]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    service_number: str,
    *,
    client: AuthenticatedClient,
    body: ChangeTransitServiceBody,
    idempotency_key: str | Unset = UNSET,

) -> ChangeTransitServiceResponse200 | Error | None:
    """ Raise the Commit or Burst

     >**Required Scope(s):** transit:update

    Raises a live service's committed rate, switches burst on, or raises its
    burst limit, as the portal's **Change Commit or Burst**. Several at once.
    Send `dryRun: true` first: the answer is the quote, what the change will
    bill, and nothing changes. Send it again without `dryRun` to make it: the
    answer is the service, and `service.changed` is sent.

    Increases only. A lower commit or burst limit, burst switched off, or a
    different `portSpeedMbps` is a `422` on that field with the reason:
    contact support for those. So is a commit above the delivery option's
    capacity, the port's speed or your account's transit ceiling, and burst
    on a delivery option that does not burst. A service that is not live is
    a `409`. If the change cannot be made just now, the answer is `503` and
    nothing has changed.

    The new charge starts today: the commit is billed at the new rate from
    today, pro rata, and your minimum term carries on as it is.

    Args:
        service_number (str):
        idempotency_key (str | Unset):
        body (ChangeTransitServiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChangeTransitServiceResponse200 | Error
     """


    return sync_detailed(
        service_number=service_number,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    service_number: str,
    *,
    client: AuthenticatedClient,
    body: ChangeTransitServiceBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[ChangeTransitServiceResponse200 | Error]:
    """ Raise the Commit or Burst

     >**Required Scope(s):** transit:update

    Raises a live service's committed rate, switches burst on, or raises its
    burst limit, as the portal's **Change Commit or Burst**. Several at once.
    Send `dryRun: true` first: the answer is the quote, what the change will
    bill, and nothing changes. Send it again without `dryRun` to make it: the
    answer is the service, and `service.changed` is sent.

    Increases only. A lower commit or burst limit, burst switched off, or a
    different `portSpeedMbps` is a `422` on that field with the reason:
    contact support for those. So is a commit above the delivery option's
    capacity, the port's speed or your account's transit ceiling, and burst
    on a delivery option that does not burst. A service that is not live is
    a `409`. If the change cannot be made just now, the answer is `503` and
    nothing has changed.

    The new charge starts today: the commit is billed at the new rate from
    today, pro rata, and your minimum term carries on as it is.

    Args:
        service_number (str):
        idempotency_key (str | Unset):
        body (ChangeTransitServiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChangeTransitServiceResponse200 | Error]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    service_number: str,
    *,
    client: AuthenticatedClient,
    body: ChangeTransitServiceBody,
    idempotency_key: str | Unset = UNSET,

) -> ChangeTransitServiceResponse200 | Error | None:
    """ Raise the Commit or Burst

     >**Required Scope(s):** transit:update

    Raises a live service's committed rate, switches burst on, or raises its
    burst limit, as the portal's **Change Commit or Burst**. Several at once.
    Send `dryRun: true` first: the answer is the quote, what the change will
    bill, and nothing changes. Send it again without `dryRun` to make it: the
    answer is the service, and `service.changed` is sent.

    Increases only. A lower commit or burst limit, burst switched off, or a
    different `portSpeedMbps` is a `422` on that field with the reason:
    contact support for those. So is a commit above the delivery option's
    capacity, the port's speed or your account's transit ceiling, and burst
    on a delivery option that does not burst. A service that is not live is
    a `409`. If the change cannot be made just now, the answer is `503` and
    nothing has changed.

    The new charge starts today: the commit is billed at the new rate from
    today, pro rata, and your minimum term carries on as it is.

    Args:
        service_number (str):
        idempotency_key (str | Unset):
        body (ChangeTransitServiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChangeTransitServiceResponse200 | Error
     """


    return (await asyncio_detailed(
        service_number=service_number,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
