from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.data_service_suspension_result import DataServiceSuspensionResult
from ...models.error import Error
from ...models.post_data_service_suspend_body import PostDataServiceSuspendBody
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    body: PostDataServiceSuspendBody,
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
        "url": "/data/services/{ref}/suspend".format(ref=quote(str(ref), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DataServiceSuspensionResult | Error | None:
    if response.status_code == 200:
        response_200 = DataServiceSuspensionResult.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[DataServiceSuspensionResult | Error]:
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
    body: PostDataServiceSuspendBody,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[DataServiceSuspensionResult | Error]:
    """ Suspend a Service

     Stops the end user connecting, as the portal's Suspend does. The call is
    the same for an NBN and an Opticomm service.

    **This is not a disconnection.** The carrier is not asked, the service
    stays in place, and it keeps billing. Use it for abuse, an unpaid end
    user, or at the end user's own request. To end a service, disconnect it.

    You can suspend a service only where Check Networks runs its sign-in.
    `suspension.offered` on GET /data/services/{ref} says whether you can,
    and `suspension.notOfferedReason` says why not. Any other service answers
    `409` with that reason, and so does one already suspended.

    With `forNonPayment=true`, a service whose end user has nothing overdue
    except amounts on hold for a dispute or a complaint answers `409`. One
    whose end user has a financial hardship case
    open, or an application waiting for you, answers `409` unless they have
    accepted an offer that includes a temporary suspension or you send
    `endUserRequested=true`. That offer never allows one with
    `forNonPayment=true`.

    The suspension takes effect within the time `takesEffect` gives. Any
    session online is dropped, and the end user cannot connect again until
    the service is resumed. A reason is required. It is recorded against the
    service. The `service.suspended` webhook says the service is suspended.

    Args:
        ref (str):
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):
        body (PostDataServiceSuspendBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataServiceSuspensionResult | Error]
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
    body: PostDataServiceSuspendBody,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> DataServiceSuspensionResult | Error | None:
    """ Suspend a Service

     Stops the end user connecting, as the portal's Suspend does. The call is
    the same for an NBN and an Opticomm service.

    **This is not a disconnection.** The carrier is not asked, the service
    stays in place, and it keeps billing. Use it for abuse, an unpaid end
    user, or at the end user's own request. To end a service, disconnect it.

    You can suspend a service only where Check Networks runs its sign-in.
    `suspension.offered` on GET /data/services/{ref} says whether you can,
    and `suspension.notOfferedReason` says why not. Any other service answers
    `409` with that reason, and so does one already suspended.

    With `forNonPayment=true`, a service whose end user has nothing overdue
    except amounts on hold for a dispute or a complaint answers `409`. One
    whose end user has a financial hardship case
    open, or an application waiting for you, answers `409` unless they have
    accepted an offer that includes a temporary suspension or you send
    `endUserRequested=true`. That offer never allows one with
    `forNonPayment=true`.

    The suspension takes effect within the time `takesEffect` gives. Any
    session online is dropped, and the end user cannot connect again until
    the service is resumed. A reason is required. It is recorded against the
    service. The `service.suspended` webhook says the service is suspended.

    Args:
        ref (str):
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):
        body (PostDataServiceSuspendBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataServiceSuspensionResult | Error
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
    body: PostDataServiceSuspendBody,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[DataServiceSuspensionResult | Error]:
    """ Suspend a Service

     Stops the end user connecting, as the portal's Suspend does. The call is
    the same for an NBN and an Opticomm service.

    **This is not a disconnection.** The carrier is not asked, the service
    stays in place, and it keeps billing. Use it for abuse, an unpaid end
    user, or at the end user's own request. To end a service, disconnect it.

    You can suspend a service only where Check Networks runs its sign-in.
    `suspension.offered` on GET /data/services/{ref} says whether you can,
    and `suspension.notOfferedReason` says why not. Any other service answers
    `409` with that reason, and so does one already suspended.

    With `forNonPayment=true`, a service whose end user has nothing overdue
    except amounts on hold for a dispute or a complaint answers `409`. One
    whose end user has a financial hardship case
    open, or an application waiting for you, answers `409` unless they have
    accepted an offer that includes a temporary suspension or you send
    `endUserRequested=true`. That offer never allows one with
    `forNonPayment=true`.

    The suspension takes effect within the time `takesEffect` gives. Any
    session online is dropped, and the end user cannot connect again until
    the service is resumed. A reason is required. It is recorded against the
    service. The `service.suspended` webhook says the service is suspended.

    Args:
        ref (str):
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):
        body (PostDataServiceSuspendBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataServiceSuspensionResult | Error]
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
    body: PostDataServiceSuspendBody,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> DataServiceSuspensionResult | Error | None:
    """ Suspend a Service

     Stops the end user connecting, as the portal's Suspend does. The call is
    the same for an NBN and an Opticomm service.

    **This is not a disconnection.** The carrier is not asked, the service
    stays in place, and it keeps billing. Use it for abuse, an unpaid end
    user, or at the end user's own request. To end a service, disconnect it.

    You can suspend a service only where Check Networks runs its sign-in.
    `suspension.offered` on GET /data/services/{ref} says whether you can,
    and `suspension.notOfferedReason` says why not. Any other service answers
    `409` with that reason, and so does one already suspended.

    With `forNonPayment=true`, a service whose end user has nothing overdue
    except amounts on hold for a dispute or a complaint answers `409`. One
    whose end user has a financial hardship case
    open, or an application waiting for you, answers `409` unless they have
    accepted an offer that includes a temporary suspension or you send
    `endUserRequested=true`. That offer never allows one with
    `forNonPayment=true`.

    The suspension takes effect within the time `takesEffect` gives. Any
    session online is dropped, and the end user cannot connect again until
    the service is resumed. A reason is required. It is recorded against the
    service. The `service.suspended` webhook says the service is suspended.

    Args:
        ref (str):
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):
        body (PostDataServiceSuspendBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataServiceSuspensionResult | Error
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
body=body,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
idempotency_key=idempotency_key,

    )).parsed
