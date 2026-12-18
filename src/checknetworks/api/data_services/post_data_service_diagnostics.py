from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_data_service_diagnostics_body import PostDataServiceDiagnosticsBody
from ...models.post_data_service_diagnostics_response_202 import PostDataServiceDiagnosticsResponse202
from ...models.post_data_service_diagnostics_response_409 import PostDataServiceDiagnosticsResponse409
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    body: PostDataServiceDiagnosticsBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/services/{ref}/diagnostics".format(ref=quote(str(ref), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostDataServiceDiagnosticsResponse202 | PostDataServiceDiagnosticsResponse409 | None:
    if response.status_code == 202:
        response_202 = PostDataServiceDiagnosticsResponse202.from_dict(response.json())



        return response_202

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = PostDataServiceDiagnosticsResponse409.from_dict(response.json())



        return response_409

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostDataServiceDiagnosticsResponse202 | PostDataServiceDiagnosticsResponse409]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PostDataServiceDiagnosticsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataServiceDiagnosticsResponse202 | PostDataServiceDiagnosticsResponse409]:
    """ Run a Line Test on a Service

     Runs one of the tests that `GET /data/services/{ref}/diagnostics/types`
    lists for the service, on either network. Send that test's `inputs`. An
    input you leave out takes its `default`. An input the test does not take
    is `422`, and so is a missing required one. The service must be live.

    It answers `202` with the test's id. The result comes from the carrier
    later, and you read it on `GET /data/diagnostics/{id}`. While the same
    test is still running on the service, a second one is `409`, and
    `error.runningTestId` names the one running. We ask nothing of the
    carrier. When the carrier's test system is down, you get `503` with
    `Retry-After`.

    Limit: 30 per minute for the account (carrier write).

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceDiagnosticsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataServiceDiagnosticsResponse202 | PostDataServiceDiagnosticsResponse409]
     """


    kwargs = _get_kwargs(
        ref=ref,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PostDataServiceDiagnosticsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataServiceDiagnosticsResponse202 | PostDataServiceDiagnosticsResponse409 | None:
    """ Run a Line Test on a Service

     Runs one of the tests that `GET /data/services/{ref}/diagnostics/types`
    lists for the service, on either network. Send that test's `inputs`. An
    input you leave out takes its `default`. An input the test does not take
    is `422`, and so is a missing required one. The service must be live.

    It answers `202` with the test's id. The result comes from the carrier
    later, and you read it on `GET /data/diagnostics/{id}`. While the same
    test is still running on the service, a second one is `409`, and
    `error.runningTestId` names the one running. We ask nothing of the
    carrier. When the carrier's test system is down, you get `503` with
    `Retry-After`.

    Limit: 30 per minute for the account (carrier write).

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceDiagnosticsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataServiceDiagnosticsResponse202 | PostDataServiceDiagnosticsResponse409
     """


    return sync_detailed(
        ref=ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PostDataServiceDiagnosticsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataServiceDiagnosticsResponse202 | PostDataServiceDiagnosticsResponse409]:
    """ Run a Line Test on a Service

     Runs one of the tests that `GET /data/services/{ref}/diagnostics/types`
    lists for the service, on either network. Send that test's `inputs`. An
    input you leave out takes its `default`. An input the test does not take
    is `422`, and so is a missing required one. The service must be live.

    It answers `202` with the test's id. The result comes from the carrier
    later, and you read it on `GET /data/diagnostics/{id}`. While the same
    test is still running on the service, a second one is `409`, and
    `error.runningTestId` names the one running. We ask nothing of the
    carrier. When the carrier's test system is down, you get `503` with
    `Retry-After`.

    Limit: 30 per minute for the account (carrier write).

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceDiagnosticsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataServiceDiagnosticsResponse202 | PostDataServiceDiagnosticsResponse409]
     """


    kwargs = _get_kwargs(
        ref=ref,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PostDataServiceDiagnosticsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataServiceDiagnosticsResponse202 | PostDataServiceDiagnosticsResponse409 | None:
    """ Run a Line Test on a Service

     Runs one of the tests that `GET /data/services/{ref}/diagnostics/types`
    lists for the service, on either network. Send that test's `inputs`. An
    input you leave out takes its `default`. An input the test does not take
    is `422`, and so is a missing required one. The service must be live.

    It answers `202` with the test's id. The result comes from the carrier
    later, and you read it on `GET /data/diagnostics/{id}`. While the same
    test is still running on the service, a second one is `409`, and
    `error.runningTestId` names the one running. We ask nothing of the
    carrier. When the carrier's test system is down, you get `503` with
    `Retry-After`.

    Limit: 30 per minute for the account (carrier write).

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceDiagnosticsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataServiceDiagnosticsResponse202 | PostDataServiceDiagnosticsResponse409
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
