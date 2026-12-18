from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...types import File, FileTypes
from io import BytesIO
from typing import cast



def _get_kwargs(
    service_number: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/transit/services/{service_number}/loa".format(service_number=quote(str(service_number), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | File | None:
    if response.status_code == 200:
        response_200 = File(
             payload = BytesIO(response.content)
        )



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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | File]:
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

) -> Response[Error | File]:
    """ Get IP Transit Letter of Authority

     >**Required Scope(s):** transit:read

    Returns the service's Letter of Authority (LoA) as a PDF: the same file
    the portal's Download gives, named the same way. A cross-connect
    handoff needs it to order the cross-connect at the data centre.

    The service's `hasLoa` says whether it has one, and `loaIssuedAt` when
    it was issued. A service with no LoA, or another account's, answers
    `404`. If the LoA cannot be made just then, the answer is `503` with
    `Retry-After`. Try again then.

    Args:
        service_number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | File]
     """


    kwargs = _get_kwargs(
        service_number=service_number,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    service_number: str,
    *,
    client: AuthenticatedClient,

) -> Error | File | None:
    """ Get IP Transit Letter of Authority

     >**Required Scope(s):** transit:read

    Returns the service's Letter of Authority (LoA) as a PDF: the same file
    the portal's Download gives, named the same way. A cross-connect
    handoff needs it to order the cross-connect at the data centre.

    The service's `hasLoa` says whether it has one, and `loaIssuedAt` when
    it was issued. A service with no LoA, or another account's, answers
    `404`. If the LoA cannot be made just then, the answer is `503` with
    `Retry-After`. Try again then.

    Args:
        service_number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | File
     """


    return sync_detailed(
        service_number=service_number,
client=client,

    ).parsed

async def asyncio_detailed(
    service_number: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | File]:
    """ Get IP Transit Letter of Authority

     >**Required Scope(s):** transit:read

    Returns the service's Letter of Authority (LoA) as a PDF: the same file
    the portal's Download gives, named the same way. A cross-connect
    handoff needs it to order the cross-connect at the data centre.

    The service's `hasLoa` says whether it has one, and `loaIssuedAt` when
    it was issued. A service with no LoA, or another account's, answers
    `404`. If the LoA cannot be made just then, the answer is `503` with
    `Retry-After`. Try again then.

    Args:
        service_number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | File]
     """


    kwargs = _get_kwargs(
        service_number=service_number,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    service_number: str,
    *,
    client: AuthenticatedClient,

) -> Error | File | None:
    """ Get IP Transit Letter of Authority

     >**Required Scope(s):** transit:read

    Returns the service's Letter of Authority (LoA) as a PDF: the same file
    the portal's Download gives, named the same way. A cross-connect
    handoff needs it to order the cross-connect at the data centre.

    The service's `hasLoa` says whether it has one, and `loaIssuedAt` when
    it was issued. A service with no LoA, or another account's, answers
    `404`. If the LoA cannot be made just then, the answer is `503` with
    `Retry-After`. Try again then.

    Args:
        service_number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | File
     """


    return (await asyncio_detailed(
        service_number=service_number,
client=client,

    )).parsed
