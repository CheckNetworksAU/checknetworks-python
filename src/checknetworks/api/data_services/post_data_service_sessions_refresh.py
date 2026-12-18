from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_data_service_sessions_refresh_response_202 import PostDataServiceSessionsRefreshResponse202
from ...models.post_data_service_sessions_refresh_response_409 import PostDataServiceSessionsRefreshResponse409
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/services/{ref}/sessions/refresh".format(ref=quote(str(ref), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostDataServiceSessionsRefreshResponse202 | PostDataServiceSessionsRefreshResponse409 | None:
    if response.status_code == 202:
        response_202 = PostDataServiceSessionsRefreshResponse202.from_dict(response.json())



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
        response_409 = PostDataServiceSessionsRefreshResponse409.from_dict(response.json())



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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostDataServiceSessionsRefreshResponse202 | PostDataServiceSessionsRefreshResponse409]:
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
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataServiceSessionsRefreshResponse202 | PostDataServiceSessionsRefreshResponse409]:
    """ Refresh a Service's Sessions

     Asks Opticomm for the service's sessions now, by starting a Session
    History test there. It works for an Opticomm Layer 3 service only. Our
    own network's sessions are always current. This is a request to the
    carrier, so it needs `data:update`.

    Limit: 30 per minute for the account (carrier write).

    `202` says we asked for the test. Once Opticomm answers, the sessions
    are on GET /data/services/{ref}/sessions. That is usually within a
    minute or two, and the `data.radius.sessionRetrieved` webhook says when.
    `409` says a test is already on its way. `error.testId` names it, and
    its answer will be on the read.

    Args:
        ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataServiceSessionsRefreshResponse202 | PostDataServiceSessionsRefreshResponse409]
     """


    kwargs = _get_kwargs(
        ref=ref,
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
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataServiceSessionsRefreshResponse202 | PostDataServiceSessionsRefreshResponse409 | None:
    """ Refresh a Service's Sessions

     Asks Opticomm for the service's sessions now, by starting a Session
    History test there. It works for an Opticomm Layer 3 service only. Our
    own network's sessions are always current. This is a request to the
    carrier, so it needs `data:update`.

    Limit: 30 per minute for the account (carrier write).

    `202` says we asked for the test. Once Opticomm answers, the sessions
    are on GET /data/services/{ref}/sessions. That is usually within a
    minute or two, and the `data.radius.sessionRetrieved` webhook says when.
    `409` says a test is already on its way. `error.testId` names it, and
    its answer will be on the read.

    Args:
        ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataServiceSessionsRefreshResponse202 | PostDataServiceSessionsRefreshResponse409
     """


    return sync_detailed(
        ref=ref,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataServiceSessionsRefreshResponse202 | PostDataServiceSessionsRefreshResponse409]:
    """ Refresh a Service's Sessions

     Asks Opticomm for the service's sessions now, by starting a Session
    History test there. It works for an Opticomm Layer 3 service only. Our
    own network's sessions are always current. This is a request to the
    carrier, so it needs `data:update`.

    Limit: 30 per minute for the account (carrier write).

    `202` says we asked for the test. Once Opticomm answers, the sessions
    are on GET /data/services/{ref}/sessions. That is usually within a
    minute or two, and the `data.radius.sessionRetrieved` webhook says when.
    `409` says a test is already on its way. `error.testId` names it, and
    its answer will be on the read.

    Args:
        ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataServiceSessionsRefreshResponse202 | PostDataServiceSessionsRefreshResponse409]
     """


    kwargs = _get_kwargs(
        ref=ref,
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
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataServiceSessionsRefreshResponse202 | PostDataServiceSessionsRefreshResponse409 | None:
    """ Refresh a Service's Sessions

     Asks Opticomm for the service's sessions now, by starting a Session
    History test there. It works for an Opticomm Layer 3 service only. Our
    own network's sessions are always current. This is a request to the
    carrier, so it needs `data:update`.

    Limit: 30 per minute for the account (carrier write).

    `202` says we asked for the test. Once Opticomm answers, the sessions
    are on GET /data/services/{ref}/sessions. That is usually within a
    minute or two, and the `data.radius.sessionRetrieved` webhook says when.
    `409` says a test is already on its way. `error.testId` names it, and
    its answer will be on the read.

    Args:
        ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataServiceSessionsRefreshResponse202 | PostDataServiceSessionsRefreshResponse409
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
idempotency_key=idempotency_key,

    )).parsed
