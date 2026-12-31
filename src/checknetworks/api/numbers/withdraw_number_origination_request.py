from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.withdraw_number_origination_request_response_200 import WithdrawNumberOriginationRequestResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    number: str,
    id: int,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/numbers/{number}/origination-requests/{id}/withdraw".format(number=quote(str(number), safe=""),id=quote(str(id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | WithdrawNumberOriginationRequestResponse200 | None:
    if response.status_code == 200:
        response_200 = WithdrawNumberOriginationRequestResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | WithdrawNumberOriginationRequestResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    number: str,
    id: int,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | WithdrawNumberOriginationRequestResponse200]:
    """ Withdraw a Do Not Carry Request

     >**Required Scope(s):** voice:update

    Takes back a `doNotCarryAdd` or `doNotCarryRemove` request while it waits
    for us. You can withdraw one your end user made in your portal too. The
    number stays as it is. A request made for a whole block in the portal is
    withdrawn for every number it covers.

    A request we have already decided is a 409, and so is an
    `externalOrigination` or `block` request. Withdrawing a request that is
    already withdrawn answers 200.

    Args:
        number (str):
        id (int):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WithdrawNumberOriginationRequestResponse200]
     """


    kwargs = _get_kwargs(
        number=number,
id=id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    number: str,
    id: int,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | WithdrawNumberOriginationRequestResponse200 | None:
    """ Withdraw a Do Not Carry Request

     >**Required Scope(s):** voice:update

    Takes back a `doNotCarryAdd` or `doNotCarryRemove` request while it waits
    for us. You can withdraw one your end user made in your portal too. The
    number stays as it is. A request made for a whole block in the portal is
    withdrawn for every number it covers.

    A request we have already decided is a 409, and so is an
    `externalOrigination` or `block` request. Withdrawing a request that is
    already withdrawn answers 200.

    Args:
        number (str):
        id (int):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WithdrawNumberOriginationRequestResponse200
     """


    return sync_detailed(
        number=number,
id=id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    number: str,
    id: int,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | WithdrawNumberOriginationRequestResponse200]:
    """ Withdraw a Do Not Carry Request

     >**Required Scope(s):** voice:update

    Takes back a `doNotCarryAdd` or `doNotCarryRemove` request while it waits
    for us. You can withdraw one your end user made in your portal too. The
    number stays as it is. A request made for a whole block in the portal is
    withdrawn for every number it covers.

    A request we have already decided is a 409, and so is an
    `externalOrigination` or `block` request. Withdrawing a request that is
    already withdrawn answers 200.

    Args:
        number (str):
        id (int):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WithdrawNumberOriginationRequestResponse200]
     """


    kwargs = _get_kwargs(
        number=number,
id=id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    number: str,
    id: int,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | WithdrawNumberOriginationRequestResponse200 | None:
    """ Withdraw a Do Not Carry Request

     >**Required Scope(s):** voice:update

    Takes back a `doNotCarryAdd` or `doNotCarryRemove` request while it waits
    for us. You can withdraw one your end user made in your portal too. The
    number stays as it is. A request made for a whole block in the portal is
    withdrawn for every number it covers.

    A request we have already decided is a 409, and so is an
    `externalOrigination` or `block` request. Withdrawing a request that is
    already withdrawn answers 200.

    Args:
        number (str):
        id (int):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WithdrawNumberOriginationRequestResponse200
     """


    return (await asyncio_detailed(
        number=number,
id=id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
