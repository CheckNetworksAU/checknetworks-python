from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.data_service_suspension_result import DataServiceSuspensionResult
from ...models.error import Error
from ...models.post_data_service_resume_body import PostDataServiceResumeBody
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    body: PostDataServiceResumeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/services/{ref}/resume".format(ref=quote(str(ref), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DataServiceSuspensionResult | Error | None:
    if response.status_code == 200:
        response_200 = DataServiceSuspensionResult.from_dict(response.json())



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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[DataServiceSuspensionResult | Error]:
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
    body: PostDataServiceResumeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[DataServiceSuspensionResult | Error]:
    """ Resume a Suspended Service

     Lifts a suspension you placed, here or in the portal, as the portal's
    Resume does. The end user can connect again within the time
    `takesEffect` gives, and the `service.resumed` webhook says when the
    service is live again.

    A service also suspended for an unpaid account stays suspended until
    that is cleared, and its `status` still reads Suspended. Lifting your
    suspension never lifts that one.

    Only Check Networks can lift a suspension it placed. That answers `409`
    and the service stays suspended, so contact support. A service with no
    suspension of yours to lift answers `409` too. A reason is required. It
    is recorded against the service.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceResumeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataServiceSuspensionResult | Error]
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
    body: PostDataServiceResumeBody,
    idempotency_key: str | Unset = UNSET,

) -> DataServiceSuspensionResult | Error | None:
    """ Resume a Suspended Service

     Lifts a suspension you placed, here or in the portal, as the portal's
    Resume does. The end user can connect again within the time
    `takesEffect` gives, and the `service.resumed` webhook says when the
    service is live again.

    A service also suspended for an unpaid account stays suspended until
    that is cleared, and its `status` still reads Suspended. Lifting your
    suspension never lifts that one.

    Only Check Networks can lift a suspension it placed. That answers `409`
    and the service stays suspended, so contact support. A service with no
    suspension of yours to lift answers `409` too. A reason is required. It
    is recorded against the service.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceResumeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataServiceSuspensionResult | Error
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
    body: PostDataServiceResumeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[DataServiceSuspensionResult | Error]:
    """ Resume a Suspended Service

     Lifts a suspension you placed, here or in the portal, as the portal's
    Resume does. The end user can connect again within the time
    `takesEffect` gives, and the `service.resumed` webhook says when the
    service is live again.

    A service also suspended for an unpaid account stays suspended until
    that is cleared, and its `status` still reads Suspended. Lifting your
    suspension never lifts that one.

    Only Check Networks can lift a suspension it placed. That answers `409`
    and the service stays suspended, so contact support. A service with no
    suspension of yours to lift answers `409` too. A reason is required. It
    is recorded against the service.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceResumeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataServiceSuspensionResult | Error]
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
    body: PostDataServiceResumeBody,
    idempotency_key: str | Unset = UNSET,

) -> DataServiceSuspensionResult | Error | None:
    """ Resume a Suspended Service

     Lifts a suspension you placed, here or in the portal, as the portal's
    Resume does. The end user can connect again within the time
    `takesEffect` gives, and the `service.resumed` webhook says when the
    service is live again.

    A service also suspended for an unpaid account stays suspended until
    that is cleared, and its `status` still reads Suspended. Lifting your
    suspension never lifts that one.

    Only Check Networks can lift a suspension it placed. That answers `409`
    and the service stays suspended, so contact support. A service with no
    suspension of yours to lift answers `409` too. A reason is required. It
    is recorded against the service.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PostDataServiceResumeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataServiceSuspensionResult | Error
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
