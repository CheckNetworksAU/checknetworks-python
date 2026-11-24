from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.opticomm_service_test_ack import OpticommServiceTestAck
from ...models.post_opticomm_service_test_body import PostOpticommServiceTestBody
from typing import cast



def _get_kwargs(
    *,
    body: PostOpticommServiceTestBody,
    idempotency_key: str,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/opticomm/serviceTest",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | OpticommServiceTestAck | None:
    if response.status_code == 200:
        response_200 = OpticommServiceTestAck.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | OpticommServiceTestAck]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostOpticommServiceTestBody,
    idempotency_key: str,

) -> Response[Error | OpticommServiceTestAck]:
    """ Request a Service Test

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Request a diagnostic test — the upstream npis-diagnostics surface's
    only operation, with its own body shape: name the service
    (`serviceRef.id`, the OAC #) and the test template
    (`testSpecificationRef.id`, from the service's
    `/opticomm/diagnostics/service/{serviceRef}/test_types` catalogue).
    Answers the carrier-style acknowledgement; upstream has no result
    read — progress and results arrive by callback onto
    `/opticomm/diagnostics/{testRef}`. A webhook subscribed to
    `diagnostic.completed` is told once the test finishes, with its result.

    A test the service's delivery layer cannot run (the RADIUS-side tests
    on a service where Check Networks provides the Layer 3) is refused
    synchronously rather than failing later by callback. `externalId` is
    YOUR reference and is held on the Check Networks side.

    Args:
        idempotency_key (str):
        body (PostOpticommServiceTestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OpticommServiceTestAck]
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
    body: PostOpticommServiceTestBody,
    idempotency_key: str,

) -> Error | OpticommServiceTestAck | None:
    """ Request a Service Test

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Request a diagnostic test — the upstream npis-diagnostics surface's
    only operation, with its own body shape: name the service
    (`serviceRef.id`, the OAC #) and the test template
    (`testSpecificationRef.id`, from the service's
    `/opticomm/diagnostics/service/{serviceRef}/test_types` catalogue).
    Answers the carrier-style acknowledgement; upstream has no result
    read — progress and results arrive by callback onto
    `/opticomm/diagnostics/{testRef}`. A webhook subscribed to
    `diagnostic.completed` is told once the test finishes, with its result.

    A test the service's delivery layer cannot run (the RADIUS-side tests
    on a service where Check Networks provides the Layer 3) is refused
    synchronously rather than failing later by callback. `externalId` is
    YOUR reference and is held on the Check Networks side.

    Args:
        idempotency_key (str):
        body (PostOpticommServiceTestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OpticommServiceTestAck
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostOpticommServiceTestBody,
    idempotency_key: str,

) -> Response[Error | OpticommServiceTestAck]:
    """ Request a Service Test

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Request a diagnostic test — the upstream npis-diagnostics surface's
    only operation, with its own body shape: name the service
    (`serviceRef.id`, the OAC #) and the test template
    (`testSpecificationRef.id`, from the service's
    `/opticomm/diagnostics/service/{serviceRef}/test_types` catalogue).
    Answers the carrier-style acknowledgement; upstream has no result
    read — progress and results arrive by callback onto
    `/opticomm/diagnostics/{testRef}`. A webhook subscribed to
    `diagnostic.completed` is told once the test finishes, with its result.

    A test the service's delivery layer cannot run (the RADIUS-side tests
    on a service where Check Networks provides the Layer 3) is refused
    synchronously rather than failing later by callback. `externalId` is
    YOUR reference and is held on the Check Networks side.

    Args:
        idempotency_key (str):
        body (PostOpticommServiceTestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OpticommServiceTestAck]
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
    body: PostOpticommServiceTestBody,
    idempotency_key: str,

) -> Error | OpticommServiceTestAck | None:
    """ Request a Service Test

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Request a diagnostic test — the upstream npis-diagnostics surface's
    only operation, with its own body shape: name the service
    (`serviceRef.id`, the OAC #) and the test template
    (`testSpecificationRef.id`, from the service's
    `/opticomm/diagnostics/service/{serviceRef}/test_types` catalogue).
    Answers the carrier-style acknowledgement; upstream has no result
    read — progress and results arrive by callback onto
    `/opticomm/diagnostics/{testRef}`. A webhook subscribed to
    `diagnostic.completed` is told once the test finishes, with its result.

    A test the service's delivery layer cannot run (the RADIUS-side tests
    on a service where Check Networks provides the Layer 3) is refused
    synchronously rather than failing later by callback. `externalId` is
    YOUR reference and is held on the Check Networks side.

    Args:
        idempotency_key (str):
        body (PostOpticommServiceTestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OpticommServiceTestAck
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
