from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_transit_service_response_202 import DeleteTransitServiceResponse202
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    service_number: str,
    *,
    acknowledge_early_termination: bool | Unset = False,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    params["acknowledgeEarlyTermination"] = acknowledge_early_termination

    params["endUserRequested"] = end_user_requested

    params["forNonPayment"] = for_non_payment


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/transit/services/{service_number}".format(service_number=quote(str(service_number), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DeleteTransitServiceResponse202 | Error | None:
    if response.status_code == 202:
        response_202 = DeleteTransitServiceResponse202.from_dict(response.json())



        return response_202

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[DeleteTransitServiceResponse202 | Error]:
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
    acknowledge_early_termination: bool | Unset = False,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[DeleteTransitServiceResponse202 | Error]:
    """ Cease an IP Transit Service

     >**Required Scope(s):** transit:delete

    Ceases one of your IP transit services, as Cancel on the portal's
    service page does. We take the service down on our side shortly after.
    It then answers `state: cancelled`, and the `service.disconnected`
    event is sent. Price it first with `GET
    /transit/services/{serviceNumber}/cease-quote`.

    A service still in contract has an early termination charge. The first
    request answers `422` with the code `charge_acknowledgement_required`
    and the charge in `error.charge`. Send `acknowledgeEarlyTermination=true`
    to accept it and cease the service. The charge is the cease quote's,
    and it is billed with the cease on your next invoice.

    A service that cannot be ceased from its state answers `409`. Another
    account's service answers `404`. If we cannot submit the cease just
    then, the answer is `503`, and nothing is ceased or charged. Try again
    shortly.

    Args:
        service_number (str):
        acknowledge_early_termination (bool | Unset):  Default: False.
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteTransitServiceResponse202 | Error]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
acknowledge_early_termination=acknowledge_early_termination,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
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
    acknowledge_early_termination: bool | Unset = False,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> DeleteTransitServiceResponse202 | Error | None:
    """ Cease an IP Transit Service

     >**Required Scope(s):** transit:delete

    Ceases one of your IP transit services, as Cancel on the portal's
    service page does. We take the service down on our side shortly after.
    It then answers `state: cancelled`, and the `service.disconnected`
    event is sent. Price it first with `GET
    /transit/services/{serviceNumber}/cease-quote`.

    A service still in contract has an early termination charge. The first
    request answers `422` with the code `charge_acknowledgement_required`
    and the charge in `error.charge`. Send `acknowledgeEarlyTermination=true`
    to accept it and cease the service. The charge is the cease quote's,
    and it is billed with the cease on your next invoice.

    A service that cannot be ceased from its state answers `409`. Another
    account's service answers `404`. If we cannot submit the cease just
    then, the answer is `503`, and nothing is ceased or charged. Try again
    shortly.

    Args:
        service_number (str):
        acknowledge_early_termination (bool | Unset):  Default: False.
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteTransitServiceResponse202 | Error
     """


    return sync_detailed(
        service_number=service_number,
client=client,
acknowledge_early_termination=acknowledge_early_termination,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    service_number: str,
    *,
    client: AuthenticatedClient,
    acknowledge_early_termination: bool | Unset = False,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[DeleteTransitServiceResponse202 | Error]:
    """ Cease an IP Transit Service

     >**Required Scope(s):** transit:delete

    Ceases one of your IP transit services, as Cancel on the portal's
    service page does. We take the service down on our side shortly after.
    It then answers `state: cancelled`, and the `service.disconnected`
    event is sent. Price it first with `GET
    /transit/services/{serviceNumber}/cease-quote`.

    A service still in contract has an early termination charge. The first
    request answers `422` with the code `charge_acknowledgement_required`
    and the charge in `error.charge`. Send `acknowledgeEarlyTermination=true`
    to accept it and cease the service. The charge is the cease quote's,
    and it is billed with the cease on your next invoice.

    A service that cannot be ceased from its state answers `409`. Another
    account's service answers `404`. If we cannot submit the cease just
    then, the answer is `503`, and nothing is ceased or charged. Try again
    shortly.

    Args:
        service_number (str):
        acknowledge_early_termination (bool | Unset):  Default: False.
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteTransitServiceResponse202 | Error]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
acknowledge_early_termination=acknowledge_early_termination,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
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
    acknowledge_early_termination: bool | Unset = False,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> DeleteTransitServiceResponse202 | Error | None:
    """ Cease an IP Transit Service

     >**Required Scope(s):** transit:delete

    Ceases one of your IP transit services, as Cancel on the portal's
    service page does. We take the service down on our side shortly after.
    It then answers `state: cancelled`, and the `service.disconnected`
    event is sent. Price it first with `GET
    /transit/services/{serviceNumber}/cease-quote`.

    A service still in contract has an early termination charge. The first
    request answers `422` with the code `charge_acknowledgement_required`
    and the charge in `error.charge`. Send `acknowledgeEarlyTermination=true`
    to accept it and cease the service. The charge is the cease quote's,
    and it is billed with the cease on your next invoice.

    A service that cannot be ceased from its state answers `409`. Another
    account's service answers `404`. If we cannot submit the cease just
    then, the answer is `503`, and nothing is ceased or charged. Try again
    shortly.

    Args:
        service_number (str):
        acknowledge_early_termination (bool | Unset):  Default: False.
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteTransitServiceResponse202 | Error
     """


    return (await asyncio_detailed(
        service_number=service_number,
client=client,
acknowledge_early_termination=acknowledge_early_termination,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
idempotency_key=idempotency_key,

    )).parsed
