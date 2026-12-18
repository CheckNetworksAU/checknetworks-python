from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_end_user_service_billing_response_200 import GetEndUserServiceBillingResponse200
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    assignment_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/end-users/{end_user}/services/{assignment_id}/billing".format(end_user=quote(str(end_user), safe=""),assignment_id=quote(str(assignment_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetEndUserServiceBillingResponse200 | None:
    if response.status_code == 200:
        response_200 = GetEndUserServiceBillingResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetEndUserServiceBillingResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    assignment_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetEndUserServiceBillingResponse200]:
    """ Get a Service's Billing

     >**Required Scope(s):** retail:read

    Returns the service's billing. You get the call plan pinned to the
    service, its own price and setup fee, and whether it is billed. You also
    get the price that will bill, and where that price comes from. It
    answers 404 unless your account bills its end users.

    Args:
        end_user (str):
        assignment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEndUserServiceBillingResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
assignment_id=assignment_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    assignment_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetEndUserServiceBillingResponse200 | None:
    """ Get a Service's Billing

     >**Required Scope(s):** retail:read

    Returns the service's billing. You get the call plan pinned to the
    service, its own price and setup fee, and whether it is billed. You also
    get the price that will bill, and where that price comes from. It
    answers 404 unless your account bills its end users.

    Args:
        end_user (str):
        assignment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEndUserServiceBillingResponse200
     """


    return sync_detailed(
        end_user=end_user,
assignment_id=assignment_id,
client=client,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    assignment_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetEndUserServiceBillingResponse200]:
    """ Get a Service's Billing

     >**Required Scope(s):** retail:read

    Returns the service's billing. You get the call plan pinned to the
    service, its own price and setup fee, and whether it is billed. You also
    get the price that will bill, and where that price comes from. It
    answers 404 unless your account bills its end users.

    Args:
        end_user (str):
        assignment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEndUserServiceBillingResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
assignment_id=assignment_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    assignment_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetEndUserServiceBillingResponse200 | None:
    """ Get a Service's Billing

     >**Required Scope(s):** retail:read

    Returns the service's billing. You get the call plan pinned to the
    service, its own price and setup fee, and whether it is billed. You also
    get the price that will bill, and where that price comes from. It
    answers 404 unless your account bills its end users.

    Args:
        end_user (str):
        assignment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEndUserServiceBillingResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
assignment_id=assignment_id,
client=client,

    )).parsed
