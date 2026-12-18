from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.hang_up_trunk_calls_response_202 import HangUpTrunkCallsResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    username: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/trunks/{username}/calls/hangup".format(username=quote(str(username), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | HangUpTrunkCallsResponse202 | None:
    if response.status_code == 202:
        response_202 = HangUpTrunkCallsResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | HangUpTrunkCallsResponse202]:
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
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | HangUpTrunkCallsResponse202]:
    """ Hang Up a Trunk's Live Calls

     >**Required Scope(s):** voice:update

    Ends every live call on one of your trunks in one step. You might use it
    to stop fraud. Both parties are disconnected on each call. Each call is
    billed for the time it was up. We audit the request once, with the API key
    that sent it and the counts. To stop new calls too, suspend the trunk
    first with `POST /trunks/{username}/suspend`.

    **An emergency call (000, 112 or 106) is never hung up.** It is left up
    and counted in `skipped`.

    `failed` counts calls the network could not end. Send the request again
    with a new `Idempotency-Key` to retry them. A trunk with no live calls
    answers `202` with every count `0`. A trunk that is not yours answers
    `404`.

    Args:
        username (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | HangUpTrunkCallsResponse202]
     """


    kwargs = _get_kwargs(
        username=username,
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
    idempotency_key: str | Unset = UNSET,

) -> Error | HangUpTrunkCallsResponse202 | None:
    """ Hang Up a Trunk's Live Calls

     >**Required Scope(s):** voice:update

    Ends every live call on one of your trunks in one step. You might use it
    to stop fraud. Both parties are disconnected on each call. Each call is
    billed for the time it was up. We audit the request once, with the API key
    that sent it and the counts. To stop new calls too, suspend the trunk
    first with `POST /trunks/{username}/suspend`.

    **An emergency call (000, 112 or 106) is never hung up.** It is left up
    and counted in `skipped`.

    `failed` counts calls the network could not end. Send the request again
    with a new `Idempotency-Key` to retry them. A trunk with no live calls
    answers `202` with every count `0`. A trunk that is not yours answers
    `404`.

    Args:
        username (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | HangUpTrunkCallsResponse202
     """


    return sync_detailed(
        username=username,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    username: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | HangUpTrunkCallsResponse202]:
    """ Hang Up a Trunk's Live Calls

     >**Required Scope(s):** voice:update

    Ends every live call on one of your trunks in one step. You might use it
    to stop fraud. Both parties are disconnected on each call. Each call is
    billed for the time it was up. We audit the request once, with the API key
    that sent it and the counts. To stop new calls too, suspend the trunk
    first with `POST /trunks/{username}/suspend`.

    **An emergency call (000, 112 or 106) is never hung up.** It is left up
    and counted in `skipped`.

    `failed` counts calls the network could not end. Send the request again
    with a new `Idempotency-Key` to retry them. A trunk with no live calls
    answers `202` with every count `0`. A trunk that is not yours answers
    `404`.

    Args:
        username (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | HangUpTrunkCallsResponse202]
     """


    kwargs = _get_kwargs(
        username=username,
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
    idempotency_key: str | Unset = UNSET,

) -> Error | HangUpTrunkCallsResponse202 | None:
    """ Hang Up a Trunk's Live Calls

     >**Required Scope(s):** voice:update

    Ends every live call on one of your trunks in one step. You might use it
    to stop fraud. Both parties are disconnected on each call. Each call is
    billed for the time it was up. We audit the request once, with the API key
    that sent it and the counts. To stop new calls too, suspend the trunk
    first with `POST /trunks/{username}/suspend`.

    **An emergency call (000, 112 or 106) is never hung up.** It is left up
    and counted in `skipped`.

    `failed` counts calls the network could not end. Send the request again
    with a new `Idempotency-Key` to retry them. A trunk with no live calls
    answers `202` with every count `0`. A trunk that is not yours answers
    `404`.

    Args:
        username (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | HangUpTrunkCallsResponse202
     """


    return (await asyncio_detailed(
        username=username,
client=client,
idempotency_key=idempotency_key,

    )).parsed
