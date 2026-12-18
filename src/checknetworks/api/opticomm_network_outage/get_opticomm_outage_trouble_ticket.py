from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.opticomm_trouble_ticket import OpticommTroubleTicket
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ott_id: str,
    *,
    extended: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["extended"] = extended


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/opticomm/outage/trouble-ticket/{ott_id}".format(ott_id=quote(str(ott_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | OpticommTroubleTicket | None:
    if response.status_code == 200:
        response_200 = OpticommTroubleTicket.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | OpticommTroubleTicket]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ott_id: str,
    *,
    client: AuthenticatedClient,
    extended: bool | Unset = UNSET,

) -> Response[Error | OpticommTroubleTicket]:
    """ Return Unplanned Outage (Trouble Ticket) Details

     >**Required Scope(s):** data:read

    Returns the detail of an unplanned outage. We read it live from the
    carrier and return the carrier's `TroubleTicket` document as it is.
    `?extended=true` answers the fuller record, as the carrier does. That is
    the condition, reason, estimated restoration and comments. We return it
    only when the outage affects one of your services. Its `oacIds` name
    only your own, and we leave out comment authors.

    Args:
        ott_id (str):
        extended (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OpticommTroubleTicket]
     """


    kwargs = _get_kwargs(
        ott_id=ott_id,
extended=extended,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ott_id: str,
    *,
    client: AuthenticatedClient,
    extended: bool | Unset = UNSET,

) -> Error | OpticommTroubleTicket | None:
    """ Return Unplanned Outage (Trouble Ticket) Details

     >**Required Scope(s):** data:read

    Returns the detail of an unplanned outage. We read it live from the
    carrier and return the carrier's `TroubleTicket` document as it is.
    `?extended=true` answers the fuller record, as the carrier does. That is
    the condition, reason, estimated restoration and comments. We return it
    only when the outage affects one of your services. Its `oacIds` name
    only your own, and we leave out comment authors.

    Args:
        ott_id (str):
        extended (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OpticommTroubleTicket
     """


    return sync_detailed(
        ott_id=ott_id,
client=client,
extended=extended,

    ).parsed

async def asyncio_detailed(
    ott_id: str,
    *,
    client: AuthenticatedClient,
    extended: bool | Unset = UNSET,

) -> Response[Error | OpticommTroubleTicket]:
    """ Return Unplanned Outage (Trouble Ticket) Details

     >**Required Scope(s):** data:read

    Returns the detail of an unplanned outage. We read it live from the
    carrier and return the carrier's `TroubleTicket` document as it is.
    `?extended=true` answers the fuller record, as the carrier does. That is
    the condition, reason, estimated restoration and comments. We return it
    only when the outage affects one of your services. Its `oacIds` name
    only your own, and we leave out comment authors.

    Args:
        ott_id (str):
        extended (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OpticommTroubleTicket]
     """


    kwargs = _get_kwargs(
        ott_id=ott_id,
extended=extended,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ott_id: str,
    *,
    client: AuthenticatedClient,
    extended: bool | Unset = UNSET,

) -> Error | OpticommTroubleTicket | None:
    """ Return Unplanned Outage (Trouble Ticket) Details

     >**Required Scope(s):** data:read

    Returns the detail of an unplanned outage. We read it live from the
    carrier and return the carrier's `TroubleTicket` document as it is.
    `?extended=true` answers the fuller record, as the carrier does. That is
    the condition, reason, estimated restoration and comments. We return it
    only when the outage affects one of your services. Its `oacIds` name
    only your own, and we leave out comment authors.

    Args:
        ott_id (str):
        extended (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OpticommTroubleTicket
     """


    return (await asyncio_detailed(
        ott_id=ott_id,
client=client,
extended=extended,

    )).parsed
