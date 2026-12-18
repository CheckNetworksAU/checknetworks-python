from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_request_report_response_201 import PostRequestReportResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    service_ref: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/nbn/service_health/service/{service_ref}".format(service_ref=quote(str(service_ref), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostRequestReportResponse201 | None:
    if response.status_code == 201:
        response_201 = PostRequestReportResponse201.from_dict(response.json())



        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostRequestReportResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    service_ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostRequestReportResponse201]:
    """ Request a new Service Health Report for a TC4 Service (AVC #)

     Limit: 30 per minute for the account (carrier write).

    Requests a fresh Service Health Report from the carrier. The report completes in the background.
    Subscribe a webhook to `serviceHealth.reportReady`, which we send once when the report is stored.
    Then read the report with `GET /nbn/service_health/report/{hrId}`. Or poll that endpoint.

    Args:
        service_ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostRequestReportResponse201]
     """


    kwargs = _get_kwargs(
        service_ref=service_ref,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    service_ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostRequestReportResponse201 | None:
    """ Request a new Service Health Report for a TC4 Service (AVC #)

     Limit: 30 per minute for the account (carrier write).

    Requests a fresh Service Health Report from the carrier. The report completes in the background.
    Subscribe a webhook to `serviceHealth.reportReady`, which we send once when the report is stored.
    Then read the report with `GET /nbn/service_health/report/{hrId}`. Or poll that endpoint.

    Args:
        service_ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostRequestReportResponse201
     """


    return sync_detailed(
        service_ref=service_ref,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    service_ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostRequestReportResponse201]:
    """ Request a new Service Health Report for a TC4 Service (AVC #)

     Limit: 30 per minute for the account (carrier write).

    Requests a fresh Service Health Report from the carrier. The report completes in the background.
    Subscribe a webhook to `serviceHealth.reportReady`, which we send once when the report is stored.
    Then read the report with `GET /nbn/service_health/report/{hrId}`. Or poll that endpoint.

    Args:
        service_ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostRequestReportResponse201]
     """


    kwargs = _get_kwargs(
        service_ref=service_ref,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    service_ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostRequestReportResponse201 | None:
    """ Request a new Service Health Report for a TC4 Service (AVC #)

     Limit: 30 per minute for the account (carrier write).

    Requests a fresh Service Health Report from the carrier. The report completes in the background.
    Subscribe a webhook to `serviceHealth.reportReady`, which we send once when the report is stored.
    Then read the report with `GET /nbn/service_health/report/{hrId}`. Or poll that endpoint.

    Args:
        service_ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostRequestReportResponse201
     """


    return (await asyncio_detailed(
        service_ref=service_ref,
client=client,
idempotency_key=idempotency_key,

    )).parsed
