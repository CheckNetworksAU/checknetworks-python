from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.suspend_residential_line_response_200 import SuspendResidentialLineResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    username: str,
    *,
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
        "url": "/residential-lines/{username}/suspend".format(username=quote(str(username), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SuspendResidentialLineResponse200 | None:
    if response.status_code == 200:
        response_200 = SuspendResidentialLineResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SuspendResidentialLineResponse200]:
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
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SuspendResidentialLineResponse200]:
    """ Suspend Residential Line

     >**Required Scope(s):** voice:update

    Suspends a line at once, as Suspend on the portal's line page does. A
    suspended line can't make or receive calls. Calls to its numbers are
    turned away before they ring, and its call forwarding, Do Not Disturb and
    voicemail are not used. It **can always call 000** (and 112 and 106). For
    an hour after one of those calls, calls to it are put through so the
    emergency service can call back. Calls already up carry on, and the line
    keeps billing. `POST /residential-lines/{username}/resume` reverses it.

    Suspending a line that is already suspended answers `200` with the line
    as it stands. The line then reads `status: suspended` and, when you
    suspended it, `suspendedBy: account`.

    With `forNonPayment=true`, a line whose end user has nothing overdue
    except amounts on hold for a dispute or a complaint answers `409`. One
    whose end user has a financial hardship case open, or an application
    waiting for you, answers `409` unless they have accepted an offer that
    includes a temporary suspension or you send `endUserRequested=true`. That
    offer never allows one with `forNonPayment=true`.

    Args:
        username (str):
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SuspendResidentialLineResponse200]
     """


    kwargs = _get_kwargs(
        username=username,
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
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | SuspendResidentialLineResponse200 | None:
    """ Suspend Residential Line

     >**Required Scope(s):** voice:update

    Suspends a line at once, as Suspend on the portal's line page does. A
    suspended line can't make or receive calls. Calls to its numbers are
    turned away before they ring, and its call forwarding, Do Not Disturb and
    voicemail are not used. It **can always call 000** (and 112 and 106). For
    an hour after one of those calls, calls to it are put through so the
    emergency service can call back. Calls already up carry on, and the line
    keeps billing. `POST /residential-lines/{username}/resume` reverses it.

    Suspending a line that is already suspended answers `200` with the line
    as it stands. The line then reads `status: suspended` and, when you
    suspended it, `suspendedBy: account`.

    With `forNonPayment=true`, a line whose end user has nothing overdue
    except amounts on hold for a dispute or a complaint answers `409`. One
    whose end user has a financial hardship case open, or an application
    waiting for you, answers `409` unless they have accepted an offer that
    includes a temporary suspension or you send `endUserRequested=true`. That
    offer never allows one with `forNonPayment=true`.

    Args:
        username (str):
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SuspendResidentialLineResponse200
     """


    return sync_detailed(
        username=username,
client=client,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    username: str,
    *,
    client: AuthenticatedClient,
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SuspendResidentialLineResponse200]:
    """ Suspend Residential Line

     >**Required Scope(s):** voice:update

    Suspends a line at once, as Suspend on the portal's line page does. A
    suspended line can't make or receive calls. Calls to its numbers are
    turned away before they ring, and its call forwarding, Do Not Disturb and
    voicemail are not used. It **can always call 000** (and 112 and 106). For
    an hour after one of those calls, calls to it are put through so the
    emergency service can call back. Calls already up carry on, and the line
    keeps billing. `POST /residential-lines/{username}/resume` reverses it.

    Suspending a line that is already suspended answers `200` with the line
    as it stands. The line then reads `status: suspended` and, when you
    suspended it, `suspendedBy: account`.

    With `forNonPayment=true`, a line whose end user has nothing overdue
    except amounts on hold for a dispute or a complaint answers `409`. One
    whose end user has a financial hardship case open, or an application
    waiting for you, answers `409` unless they have accepted an offer that
    includes a temporary suspension or you send `endUserRequested=true`. That
    offer never allows one with `forNonPayment=true`.

    Args:
        username (str):
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SuspendResidentialLineResponse200]
     """


    kwargs = _get_kwargs(
        username=username,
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
    end_user_requested: bool | Unset = False,
    for_non_payment: bool | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | SuspendResidentialLineResponse200 | None:
    """ Suspend Residential Line

     >**Required Scope(s):** voice:update

    Suspends a line at once, as Suspend on the portal's line page does. A
    suspended line can't make or receive calls. Calls to its numbers are
    turned away before they ring, and its call forwarding, Do Not Disturb and
    voicemail are not used. It **can always call 000** (and 112 and 106). For
    an hour after one of those calls, calls to it are put through so the
    emergency service can call back. Calls already up carry on, and the line
    keeps billing. `POST /residential-lines/{username}/resume` reverses it.

    Suspending a line that is already suspended answers `200` with the line
    as it stands. The line then reads `status: suspended` and, when you
    suspended it, `suspendedBy: account`.

    With `forNonPayment=true`, a line whose end user has nothing overdue
    except amounts on hold for a dispute or a complaint answers `409`. One
    whose end user has a financial hardship case open, or an application
    waiting for you, answers `409` unless they have accepted an offer that
    includes a temporary suspension or you send `endUserRequested=true`. That
    offer never allows one with `forNonPayment=true`.

    Args:
        username (str):
        end_user_requested (bool | Unset):  Default: False.
        for_non_payment (bool | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SuspendResidentialLineResponse200
     """


    return (await asyncio_detailed(
        username=username,
client=client,
end_user_requested=end_user_requested,
for_non_payment=for_non_payment,
idempotency_key=idempotency_key,

    )).parsed
