from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.blocked_callers import BlockedCallers
from ...models.error import Error
from ...models.update_number_blocked_callers_response_200 import UpdateNumberBlockedCallersResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    number: str,
    *,
    body: BlockedCallers,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/numbers/{number}/blocked-callers".format(number=quote(str(number), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateNumberBlockedCallersResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateNumberBlockedCallersResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateNumberBlockedCallersResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    number: str,
    *,
    client: AuthenticatedClient,
    body: BlockedCallers,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateNumberBlockedCallersResponse200]:
    """ Replace a Number's Blocked Callers

     >**Required Scope(s):** voice:update

    Replaces the list. At most 100 numbers; an entry that is not a phone
    number of 6 to 15 digits is a 422 and nothing is saved.

    Args:
        number (str):
        idempotency_key (str | Unset):
        body (BlockedCallers): The callers a number refuses before its routing chain.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateNumberBlockedCallersResponse200]
     """


    kwargs = _get_kwargs(
        number=number,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    number: str,
    *,
    client: AuthenticatedClient,
    body: BlockedCallers,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateNumberBlockedCallersResponse200 | None:
    """ Replace a Number's Blocked Callers

     >**Required Scope(s):** voice:update

    Replaces the list. At most 100 numbers; an entry that is not a phone
    number of 6 to 15 digits is a 422 and nothing is saved.

    Args:
        number (str):
        idempotency_key (str | Unset):
        body (BlockedCallers): The callers a number refuses before its routing chain.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateNumberBlockedCallersResponse200
     """


    return sync_detailed(
        number=number,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    number: str,
    *,
    client: AuthenticatedClient,
    body: BlockedCallers,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateNumberBlockedCallersResponse200]:
    """ Replace a Number's Blocked Callers

     >**Required Scope(s):** voice:update

    Replaces the list. At most 100 numbers; an entry that is not a phone
    number of 6 to 15 digits is a 422 and nothing is saved.

    Args:
        number (str):
        idempotency_key (str | Unset):
        body (BlockedCallers): The callers a number refuses before its routing chain.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateNumberBlockedCallersResponse200]
     """


    kwargs = _get_kwargs(
        number=number,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    number: str,
    *,
    client: AuthenticatedClient,
    body: BlockedCallers,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateNumberBlockedCallersResponse200 | None:
    """ Replace a Number's Blocked Callers

     >**Required Scope(s):** voice:update

    Replaces the list. At most 100 numbers; an entry that is not a phone
    number of 6 to 15 digits is a 422 and nothing is saved.

    Args:
        number (str):
        idempotency_key (str | Unset):
        body (BlockedCallers): The callers a number refuses before its routing chain.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateNumberBlockedCallersResponse200
     """


    return (await asyncio_detailed(
        number=number,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
