from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_service_test_ovc_body import PostServiceTestOvcBody
from ...models.post_service_test_ovc_response_200 import PostServiceTestOvcResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PostServiceTestOvcBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/nbn/diagnostics/ovc/service_test",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostServiceTestOvcResponse200 | None:
    if response.status_code == 200:
        response_200 = PostServiceTestOvcResponse200.from_dict(response.json())



        return response_200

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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostServiceTestOvcResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostServiceTestOvcBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostServiceTestOvcResponse200]:
    """ Request nbn™ run a test for an Enterprise Ethernet (OVC #)

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Asks nbn™ to run a diagnostic test against an Enterprise Ethernet
    service, by its OVC. The OVC must be one of your own Enterprise Ethernet
    services: any other reference answers 404. Get the results from the
    /diagnostics/{testRef} endpoint. You do not need to poll. A webhook
    subscribed to `diagnostic.completed` gets the result when the test
    finishes.

    Every request here reaches nbn™. An EE UNI-E Port Reset drops the end
    user's service while it runs, and an EE Loopback or an EE NPT Statistical
    puts test traffic on it.

    Args:
        idempotency_key (str | Unset):
        body (PostServiceTestOvcBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostServiceTestOvcResponse200]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: PostServiceTestOvcBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostServiceTestOvcResponse200 | None:
    """ Request nbn™ run a test for an Enterprise Ethernet (OVC #)

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Asks nbn™ to run a diagnostic test against an Enterprise Ethernet
    service, by its OVC. The OVC must be one of your own Enterprise Ethernet
    services: any other reference answers 404. Get the results from the
    /diagnostics/{testRef} endpoint. You do not need to poll. A webhook
    subscribed to `diagnostic.completed` gets the result when the test
    finishes.

    Every request here reaches nbn™. An EE UNI-E Port Reset drops the end
    user's service while it runs, and an EE Loopback or an EE NPT Statistical
    puts test traffic on it.

    Args:
        idempotency_key (str | Unset):
        body (PostServiceTestOvcBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostServiceTestOvcResponse200
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostServiceTestOvcBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostServiceTestOvcResponse200]:
    """ Request nbn™ run a test for an Enterprise Ethernet (OVC #)

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Asks nbn™ to run a diagnostic test against an Enterprise Ethernet
    service, by its OVC. The OVC must be one of your own Enterprise Ethernet
    services: any other reference answers 404. Get the results from the
    /diagnostics/{testRef} endpoint. You do not need to poll. A webhook
    subscribed to `diagnostic.completed` gets the result when the test
    finishes.

    Every request here reaches nbn™. An EE UNI-E Port Reset drops the end
    user's service while it runs, and an EE Loopback or an EE NPT Statistical
    puts test traffic on it.

    Args:
        idempotency_key (str | Unset):
        body (PostServiceTestOvcBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostServiceTestOvcResponse200]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PostServiceTestOvcBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostServiceTestOvcResponse200 | None:
    """ Request nbn™ run a test for an Enterprise Ethernet (OVC #)

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Asks nbn™ to run a diagnostic test against an Enterprise Ethernet
    service, by its OVC. The OVC must be one of your own Enterprise Ethernet
    services: any other reference answers 404. Get the results from the
    /diagnostics/{testRef} endpoint. You do not need to poll. A webhook
    subscribed to `diagnostic.completed` gets the result when the test
    finishes.

    Every request here reaches nbn™. An EE UNI-E Port Reset drops the end
    user's service while it runs, and an EE Loopback or an EE NPT Statistical
    puts test traffic on it.

    Args:
        idempotency_key (str | Unset):
        body (PostServiceTestOvcBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostServiceTestOvcResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
