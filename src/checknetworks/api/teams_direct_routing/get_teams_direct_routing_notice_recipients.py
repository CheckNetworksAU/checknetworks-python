from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_teams_direct_routing_notice_recipients_response_200 import GetTeamsDirectRoutingNoticeRecipientsResponse200
from typing import cast



def _get_kwargs(
    label: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/teams-direct-routing/{label}/notice-recipients".format(label=quote(str(label), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetTeamsDirectRoutingNoticeRecipientsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetTeamsDirectRoutingNoticeRecipientsResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetTeamsDirectRoutingNoticeRecipientsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    label: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetTeamsDirectRoutingNoticeRecipientsResponse200]:
    """ Get Teams Direct Routing Service Notice Recipients

     >**Required Scope(s):** voice:read

    Who we email about notices for this service, as well as anyone set for
    its end user and for your account. Only `emergencyCall` can be set for a
    service.

    Args:
        label (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTeamsDirectRoutingNoticeRecipientsResponse200]
     """


    kwargs = _get_kwargs(
        label=label,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    label: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetTeamsDirectRoutingNoticeRecipientsResponse200 | None:
    """ Get Teams Direct Routing Service Notice Recipients

     >**Required Scope(s):** voice:read

    Who we email about notices for this service, as well as anyone set for
    its end user and for your account. Only `emergencyCall` can be set for a
    service.

    Args:
        label (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTeamsDirectRoutingNoticeRecipientsResponse200
     """


    return sync_detailed(
        label=label,
client=client,

    ).parsed

async def asyncio_detailed(
    label: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetTeamsDirectRoutingNoticeRecipientsResponse200]:
    """ Get Teams Direct Routing Service Notice Recipients

     >**Required Scope(s):** voice:read

    Who we email about notices for this service, as well as anyone set for
    its end user and for your account. Only `emergencyCall` can be set for a
    service.

    Args:
        label (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTeamsDirectRoutingNoticeRecipientsResponse200]
     """


    kwargs = _get_kwargs(
        label=label,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    label: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetTeamsDirectRoutingNoticeRecipientsResponse200 | None:
    """ Get Teams Direct Routing Service Notice Recipients

     >**Required Scope(s):** voice:read

    Who we email about notices for this service, as well as anyone set for
    its end user and for your account. Only `emergencyCall` can be set for a
    service.

    Args:
        label (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTeamsDirectRoutingNoticeRecipientsResponse200
     """


    return (await asyncio_detailed(
        label=label,
client=client,

    )).parsed
