from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_life_threatening_report_body import CreateLifeThreateningReportBody
from ...models.create_life_threatening_report_response_201 import CreateLifeThreateningReportResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateLifeThreateningReportBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/life-threatening-reports",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateLifeThreateningReportResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateLifeThreateningReportResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateLifeThreateningReportResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateLifeThreateningReportBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateLifeThreateningReportResponse201 | Error]:
    """ Report a Life-Threatening Communication

     Reports a call or message to one of your end users that threatens
    someone's life.

    **First tell the person to call 000.** With a speech or hearing
    impairment, they can contact 106 from a teletypewriter (TTY). This call
    doesn't reach the police. Then phone us on the `supportPhone` it returns.

    It raises an `urgent` ticket with the category `life_threatening` and pages
    our on-call person at any hour. The details go on the end user's unwelcome
    communications case about that sender, or a new one. The ticket names no
    one.

    In the sandbox the ticket and the case are made, and nobody is paged.

    Args:
        idempotency_key (str | Unset):
        body (CreateLifeThreateningReportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateLifeThreateningReportResponse201 | Error]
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
    body: CreateLifeThreateningReportBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateLifeThreateningReportResponse201 | Error | None:
    """ Report a Life-Threatening Communication

     Reports a call or message to one of your end users that threatens
    someone's life.

    **First tell the person to call 000.** With a speech or hearing
    impairment, they can contact 106 from a teletypewriter (TTY). This call
    doesn't reach the police. Then phone us on the `supportPhone` it returns.

    It raises an `urgent` ticket with the category `life_threatening` and pages
    our on-call person at any hour. The details go on the end user's unwelcome
    communications case about that sender, or a new one. The ticket names no
    one.

    In the sandbox the ticket and the case are made, and nobody is paged.

    Args:
        idempotency_key (str | Unset):
        body (CreateLifeThreateningReportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateLifeThreateningReportResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateLifeThreateningReportBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateLifeThreateningReportResponse201 | Error]:
    """ Report a Life-Threatening Communication

     Reports a call or message to one of your end users that threatens
    someone's life.

    **First tell the person to call 000.** With a speech or hearing
    impairment, they can contact 106 from a teletypewriter (TTY). This call
    doesn't reach the police. Then phone us on the `supportPhone` it returns.

    It raises an `urgent` ticket with the category `life_threatening` and pages
    our on-call person at any hour. The details go on the end user's unwelcome
    communications case about that sender, or a new one. The ticket names no
    one.

    In the sandbox the ticket and the case are made, and nobody is paged.

    Args:
        idempotency_key (str | Unset):
        body (CreateLifeThreateningReportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateLifeThreateningReportResponse201 | Error]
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
    body: CreateLifeThreateningReportBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateLifeThreateningReportResponse201 | Error | None:
    """ Report a Life-Threatening Communication

     Reports a call or message to one of your end users that threatens
    someone's life.

    **First tell the person to call 000.** With a speech or hearing
    impairment, they can contact 106 from a teletypewriter (TTY). This call
    doesn't reach the police. Then phone us on the `supportPhone` it returns.

    It raises an `urgent` ticket with the category `life_threatening` and pages
    our on-call person at any hour. The details go on the end user's unwelcome
    communications case about that sender, or a new one. The ticket names no
    one.

    In the sandbox the ticket and the case are made, and nobody is paged.

    Args:
        idempotency_key (str | Unset):
        body (CreateLifeThreateningReportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateLifeThreateningReportResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
