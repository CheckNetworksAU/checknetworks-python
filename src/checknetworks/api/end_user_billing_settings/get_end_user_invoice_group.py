from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_end_user_invoice_group_response_200 import GetEndUserInvoiceGroupResponse200
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    group_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/end-users/{end_user}/invoice-groups/{group_id}".format(end_user=quote(str(end_user), safe=""),group_id=quote(str(group_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetEndUserInvoiceGroupResponse200 | None:
    if response.status_code == 200:
        response_200 = GetEndUserInvoiceGroupResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetEndUserInvoiceGroupResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    group_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetEndUserInvoiceGroupResponse200]:
    """ Get End User Invoice Group

     >**Required Scope(s):** retail:read

    Returns one of this end user's groups, with the services in it.

    Args:
        end_user (str):
        group_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEndUserInvoiceGroupResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
group_id=group_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    group_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetEndUserInvoiceGroupResponse200 | None:
    """ Get End User Invoice Group

     >**Required Scope(s):** retail:read

    Returns one of this end user's groups, with the services in it.

    Args:
        end_user (str):
        group_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEndUserInvoiceGroupResponse200
     """


    return sync_detailed(
        end_user=end_user,
group_id=group_id,
client=client,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    group_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetEndUserInvoiceGroupResponse200]:
    """ Get End User Invoice Group

     >**Required Scope(s):** retail:read

    Returns one of this end user's groups, with the services in it.

    Args:
        end_user (str):
        group_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEndUserInvoiceGroupResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
group_id=group_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    group_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetEndUserInvoiceGroupResponse200 | None:
    """ Get End User Invoice Group

     >**Required Scope(s):** retail:read

    Returns one of this end user's groups, with the services in it.

    Args:
        end_user (str):
        group_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEndUserInvoiceGroupResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
group_id=group_id,
client=client,

    )).parsed
