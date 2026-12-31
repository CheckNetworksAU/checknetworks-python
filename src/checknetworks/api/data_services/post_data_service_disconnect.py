from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_data_service_disconnect_body import PostDataServiceDisconnectBody
from ...models.post_data_service_disconnect_response_202 import PostDataServiceDisconnectResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    body: PostDataServiceDisconnectBody | Unset = UNSET,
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
        "url": "/data/services/{ref}/disconnect".format(ref=quote(str(ref), safe=""),),
        "params": params,
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostDataServiceDisconnectResponse202 | None:
    if response.status_code == 202:
        response_202 = PostDataServiceDisconnectResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostDataServiceDisconnectResponse202]:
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
    body: PostDataServiceDisconnectBody | Unset = UNSET,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataServiceDisconnectResponse202]:
    """ Disconnect a Service

     Disconnects the service, as the portal's Disconnect does. The call is the
    same for an NBN and an Opticomm service. It places a cease with the
    carrier, so it needs `data:delete`.

    Limit: 30 per minute for the account (carrier write).

    **Warning:** A disconnect cannot be undone once the carrier has it. To
    move the service to another provider, have the gaining provider order a
    transfer instead.

    Without `ceaseOn`, or with today, the cease goes to the carrier now. The
    service stays live until the carrier completes it, and the
    `service.disconnected` webhook says when. With a later day, up to 90 days
    ahead (Sydney time), the disconnect is booked for that day and
    `bookedChange` names it. The service stays live and billed until then.
    `DELETE /account/booked-changes/{id}` cancels the booking before that day.

    A service still in contract has an early termination charge.
    GET /data/services/{ref}/disconnect-quote prices it. The first request
    answers `422` with the code `charge_acknowledgement_required` and the
    charge in `error.charge`. Send `acknowledgeEarlyTermination: true` to
    accept it and disconnect. The charge bills when the service ceases.

    A service that has already ended is `409`. One the carrier will not
    disconnect is `422`, with the reason.

    Args:
        ref (str):
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):
        body (PostDataServiceDisconnectBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataServiceDisconnectResponse202]
     """


    kwargs = _get_kwargs(
        ref=ref,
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
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PostDataServiceDisconnectBody | Unset = UNSET,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataServiceDisconnectResponse202 | None:
    """ Disconnect a Service

     Disconnects the service, as the portal's Disconnect does. The call is the
    same for an NBN and an Opticomm service. It places a cease with the
    carrier, so it needs `data:delete`.

    Limit: 30 per minute for the account (carrier write).

    **Warning:** A disconnect cannot be undone once the carrier has it. To
    move the service to another provider, have the gaining provider order a
    transfer instead.

    Without `ceaseOn`, or with today, the cease goes to the carrier now. The
    service stays live until the carrier completes it, and the
    `service.disconnected` webhook says when. With a later day, up to 90 days
    ahead (Sydney time), the disconnect is booked for that day and
    `bookedChange` names it. The service stays live and billed until then.
    `DELETE /account/booked-changes/{id}` cancels the booking before that day.

    A service still in contract has an early termination charge.
    GET /data/services/{ref}/disconnect-quote prices it. The first request
    answers `422` with the code `charge_acknowledgement_required` and the
    charge in `error.charge`. Send `acknowledgeEarlyTermination: true` to
    accept it and disconnect. The charge bills when the service ceases.

    A service that has already ended is `409`. One the carrier will not
    disconnect is `422`, with the reason.

    Args:
        ref (str):
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):
        body (PostDataServiceDisconnectBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataServiceDisconnectResponse202
     """


    return sync_detailed(
        ref=ref,
client=client,
body=body,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PostDataServiceDisconnectBody | Unset = UNSET,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataServiceDisconnectResponse202]:
    """ Disconnect a Service

     Disconnects the service, as the portal's Disconnect does. The call is the
    same for an NBN and an Opticomm service. It places a cease with the
    carrier, so it needs `data:delete`.

    Limit: 30 per minute for the account (carrier write).

    **Warning:** A disconnect cannot be undone once the carrier has it. To
    move the service to another provider, have the gaining provider order a
    transfer instead.

    Without `ceaseOn`, or with today, the cease goes to the carrier now. The
    service stays live until the carrier completes it, and the
    `service.disconnected` webhook says when. With a later day, up to 90 days
    ahead (Sydney time), the disconnect is booked for that day and
    `bookedChange` names it. The service stays live and billed until then.
    `DELETE /account/booked-changes/{id}` cancels the booking before that day.

    A service still in contract has an early termination charge.
    GET /data/services/{ref}/disconnect-quote prices it. The first request
    answers `422` with the code `charge_acknowledgement_required` and the
    charge in `error.charge`. Send `acknowledgeEarlyTermination: true` to
    accept it and disconnect. The charge bills when the service ceases.

    A service that has already ended is `409`. One the carrier will not
    disconnect is `422`, with the reason.

    Args:
        ref (str):
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):
        body (PostDataServiceDisconnectBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataServiceDisconnectResponse202]
     """


    kwargs = _get_kwargs(
        ref=ref,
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
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PostDataServiceDisconnectBody | Unset = UNSET,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataServiceDisconnectResponse202 | None:
    """ Disconnect a Service

     Disconnects the service, as the portal's Disconnect does. The call is the
    same for an NBN and an Opticomm service. It places a cease with the
    carrier, so it needs `data:delete`.

    Limit: 30 per minute for the account (carrier write).

    **Warning:** A disconnect cannot be undone once the carrier has it. To
    move the service to another provider, have the gaining provider order a
    transfer instead.

    Without `ceaseOn`, or with today, the cease goes to the carrier now. The
    service stays live until the carrier completes it, and the
    `service.disconnected` webhook says when. With a later day, up to 90 days
    ahead (Sydney time), the disconnect is booked for that day and
    `bookedChange` names it. The service stays live and billed until then.
    `DELETE /account/booked-changes/{id}` cancels the booking before that day.

    A service still in contract has an early termination charge.
    GET /data/services/{ref}/disconnect-quote prices it. The first request
    answers `422` with the code `charge_acknowledgement_required` and the
    charge in `error.charge`. Send `acknowledgeEarlyTermination: true` to
    accept it and disconnect. The charge bills when the service ceases.

    A service that has already ended is `409`. One the carrier will not
    disconnect is `422`, with the reason.

    Args:
        ref (str):
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):
        body (PostDataServiceDisconnectBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataServiceDisconnectResponse202
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
body=body,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
idempotency_key=idempotency_key,

    )).parsed
