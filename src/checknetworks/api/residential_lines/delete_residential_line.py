from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    username: str,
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
        "url": "/residential-lines/{username}".format(username=quote(str(username), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    username: str,
    *,
    client: AuthenticatedClient,
    acknowledge_early_termination: bool | Unset = False,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Cancel Residential Line

     >**Required Scope(s):** voice:delete

    Cancels a line for good, as Cancel on the portal's line page does. Its
    billing stops. New calls are refused at once, and calls already in
    progress are ended within a minute.

    **Warning:** This action cannot be undone.

    When the line's only live number is its `defaultCallerId`, as it is once
    the number reaches the line, the cancel releases the number with the
    line. If we cannot release the number
    just then, the answer is `503` and nothing changes. Try again shortly. A
    line with any other live number answers `422`. Route that number
    somewhere else, or cancel it, first. A number porting out to another
    provider does not stop the cancel. It stays on your account, and billed,
    until the port completes.

    A line still in contract has an early termination charge. The first
    request answers `422` with the code `charge_acknowledgement_required` and
    the charge in `error.charge`. Send `acknowledgeEarlyTermination=true` to
    accept it and cancel the line. We bill the accepted charge shortly after,
    on your next invoice. If we cannot record the charge just then, the
    answer is `503` and nothing changes. The line is not cancelled and
    nothing is billed. Try again shortly.

    Once cancelled, the line answers `404`.

    Args:
        username (str):
        acknowledge_early_termination (bool | Unset):  Default: False.
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        username=username,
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
    username: str,
    *,
    client: AuthenticatedClient,
    acknowledge_early_termination: bool | Unset = False,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Cancel Residential Line

     >**Required Scope(s):** voice:delete

    Cancels a line for good, as Cancel on the portal's line page does. Its
    billing stops. New calls are refused at once, and calls already in
    progress are ended within a minute.

    **Warning:** This action cannot be undone.

    When the line's only live number is its `defaultCallerId`, as it is once
    the number reaches the line, the cancel releases the number with the
    line. If we cannot release the number
    just then, the answer is `503` and nothing changes. Try again shortly. A
    line with any other live number answers `422`. Route that number
    somewhere else, or cancel it, first. A number porting out to another
    provider does not stop the cancel. It stays on your account, and billed,
    until the port completes.

    A line still in contract has an early termination charge. The first
    request answers `422` with the code `charge_acknowledgement_required` and
    the charge in `error.charge`. Send `acknowledgeEarlyTermination=true` to
    accept it and cancel the line. We bill the accepted charge shortly after,
    on your next invoice. If we cannot record the charge just then, the
    answer is `503` and nothing changes. The line is not cancelled and
    nothing is billed. Try again shortly.

    Once cancelled, the line answers `404`.

    Args:
        username (str):
        acknowledge_early_termination (bool | Unset):  Default: False.
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        username=username,
client=client,
acknowledge_early_termination=acknowledge_early_termination,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    username: str,
    *,
    client: AuthenticatedClient,
    acknowledge_early_termination: bool | Unset = False,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Cancel Residential Line

     >**Required Scope(s):** voice:delete

    Cancels a line for good, as Cancel on the portal's line page does. Its
    billing stops. New calls are refused at once, and calls already in
    progress are ended within a minute.

    **Warning:** This action cannot be undone.

    When the line's only live number is its `defaultCallerId`, as it is once
    the number reaches the line, the cancel releases the number with the
    line. If we cannot release the number
    just then, the answer is `503` and nothing changes. Try again shortly. A
    line with any other live number answers `422`. Route that number
    somewhere else, or cancel it, first. A number porting out to another
    provider does not stop the cancel. It stays on your account, and billed,
    until the port completes.

    A line still in contract has an early termination charge. The first
    request answers `422` with the code `charge_acknowledgement_required` and
    the charge in `error.charge`. Send `acknowledgeEarlyTermination=true` to
    accept it and cancel the line. We bill the accepted charge shortly after,
    on your next invoice. If we cannot record the charge just then, the
    answer is `503` and nothing changes. The line is not cancelled and
    nothing is billed. Try again shortly.

    Once cancelled, the line answers `404`.

    Args:
        username (str):
        acknowledge_early_termination (bool | Unset):  Default: False.
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        username=username,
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
    username: str,
    *,
    client: AuthenticatedClient,
    acknowledge_early_termination: bool | Unset = False,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | None:
    """ Cancel Residential Line

     >**Required Scope(s):** voice:delete

    Cancels a line for good, as Cancel on the portal's line page does. Its
    billing stops. New calls are refused at once, and calls already in
    progress are ended within a minute.

    **Warning:** This action cannot be undone.

    When the line's only live number is its `defaultCallerId`, as it is once
    the number reaches the line, the cancel releases the number with the
    line. If we cannot release the number
    just then, the answer is `503` and nothing changes. Try again shortly. A
    line with any other live number answers `422`. Route that number
    somewhere else, or cancel it, first. A number porting out to another
    provider does not stop the cancel. It stays on your account, and billed,
    until the port completes.

    A line still in contract has an early termination charge. The first
    request answers `422` with the code `charge_acknowledgement_required` and
    the charge in `error.charge`. Send `acknowledgeEarlyTermination=true` to
    accept it and cancel the line. We bill the accepted charge shortly after,
    on your next invoice. If we cannot record the charge just then, the
    answer is `503` and nothing changes. The line is not cancelled and
    nothing is billed. Try again shortly.

    Once cancelled, the line answers `404`.

    Args:
        username (str):
        acknowledge_early_termination (bool | Unset):  Default: False.
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        username=username,
client=client,
acknowledge_early_termination=acknowledge_early_termination,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
idempotency_key=idempotency_key,

    )).parsed
