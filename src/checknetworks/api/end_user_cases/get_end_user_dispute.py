from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_end_user_dispute_response_200 import GetEndUserDisputeResponse200
from typing import cast



def _get_kwargs(
    dispute_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/end-users/disputes/{dispute_id}".format(dispute_id=quote(str(dispute_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetEndUserDisputeResponse200 | None:
    if response.status_code == 200:
        response_200 = GetEndUserDisputeResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetEndUserDisputeResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dispute_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetEndUserDisputeResponse200]:
    """ Get End-User Dispute

     >**Required Scope(s):** retail-cases:read

    Returns one dispute, with what the end user said and where your decision
    stands.

    **Your obligations.** A dispute handled through the API carries the
    same obligations as one handled in the portal, and you are responsible
    for meeting them.

    Args:
        dispute_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEndUserDisputeResponse200]
     """


    kwargs = _get_kwargs(
        dispute_id=dispute_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    dispute_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetEndUserDisputeResponse200 | None:
    """ Get End-User Dispute

     >**Required Scope(s):** retail-cases:read

    Returns one dispute, with what the end user said and where your decision
    stands.

    **Your obligations.** A dispute handled through the API carries the
    same obligations as one handled in the portal, and you are responsible
    for meeting them.

    Args:
        dispute_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEndUserDisputeResponse200
     """


    return sync_detailed(
        dispute_id=dispute_id,
client=client,

    ).parsed

async def asyncio_detailed(
    dispute_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetEndUserDisputeResponse200]:
    """ Get End-User Dispute

     >**Required Scope(s):** retail-cases:read

    Returns one dispute, with what the end user said and where your decision
    stands.

    **Your obligations.** A dispute handled through the API carries the
    same obligations as one handled in the portal, and you are responsible
    for meeting them.

    Args:
        dispute_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEndUserDisputeResponse200]
     """


    kwargs = _get_kwargs(
        dispute_id=dispute_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    dispute_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetEndUserDisputeResponse200 | None:
    """ Get End-User Dispute

     >**Required Scope(s):** retail-cases:read

    Returns one dispute, with what the end user said and where your decision
    stands.

    **Your obligations.** A dispute handled through the API carries the
    same obligations as one handled in the portal, and you are responsible
    for meeting them.

    Args:
        dispute_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEndUserDisputeResponse200
     """


    return (await asyncio_detailed(
        dispute_id=dispute_id,
client=client,

    )).parsed
