from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_unwelcome_case_body import CreateUnwelcomeCaseBody
from ...models.create_unwelcome_case_response_200 import CreateUnwelcomeCaseResponse200
from ...models.create_unwelcome_case_response_201 import CreateUnwelcomeCaseResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateUnwelcomeCaseBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/unwelcome-cases",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateUnwelcomeCaseResponse200 | CreateUnwelcomeCaseResponse201 | Error | None:
    if response.status_code == 200:
        response_200 = CreateUnwelcomeCaseResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 201:
        response_201 = CreateUnwelcomeCaseResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateUnwelcomeCaseResponse200 | CreateUnwelcomeCaseResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateUnwelcomeCaseBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateUnwelcomeCaseResponse200 | CreateUnwelcomeCaseResponse201 | Error]:
    """ Log an Unwelcome Communications Complaint

     >**Required Scope(s):** safety:update

    Logs what an end user told you about calls or messages they don't want.
    You must acknowledge it within 1 business day.

    A complaint about a sender the same end user complained about in the last
    3 years joins that case, opens it again if it was closed, and answers
    `200`. Any other complaint starts a case and answers `201`.

    If someone's life is threatened, tell them to call 000 and use
    `POST /life-threatening-reports` instead.

    Args:
        idempotency_key (str | Unset):
        body (CreateUnwelcomeCaseBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateUnwelcomeCaseResponse200 | CreateUnwelcomeCaseResponse201 | Error]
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
    body: CreateUnwelcomeCaseBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateUnwelcomeCaseResponse200 | CreateUnwelcomeCaseResponse201 | Error | None:
    """ Log an Unwelcome Communications Complaint

     >**Required Scope(s):** safety:update

    Logs what an end user told you about calls or messages they don't want.
    You must acknowledge it within 1 business day.

    A complaint about a sender the same end user complained about in the last
    3 years joins that case, opens it again if it was closed, and answers
    `200`. Any other complaint starts a case and answers `201`.

    If someone's life is threatened, tell them to call 000 and use
    `POST /life-threatening-reports` instead.

    Args:
        idempotency_key (str | Unset):
        body (CreateUnwelcomeCaseBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateUnwelcomeCaseResponse200 | CreateUnwelcomeCaseResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateUnwelcomeCaseBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateUnwelcomeCaseResponse200 | CreateUnwelcomeCaseResponse201 | Error]:
    """ Log an Unwelcome Communications Complaint

     >**Required Scope(s):** safety:update

    Logs what an end user told you about calls or messages they don't want.
    You must acknowledge it within 1 business day.

    A complaint about a sender the same end user complained about in the last
    3 years joins that case, opens it again if it was closed, and answers
    `200`. Any other complaint starts a case and answers `201`.

    If someone's life is threatened, tell them to call 000 and use
    `POST /life-threatening-reports` instead.

    Args:
        idempotency_key (str | Unset):
        body (CreateUnwelcomeCaseBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateUnwelcomeCaseResponse200 | CreateUnwelcomeCaseResponse201 | Error]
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
    body: CreateUnwelcomeCaseBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateUnwelcomeCaseResponse200 | CreateUnwelcomeCaseResponse201 | Error | None:
    """ Log an Unwelcome Communications Complaint

     >**Required Scope(s):** safety:update

    Logs what an end user told you about calls or messages they don't want.
    You must acknowledge it within 1 business day.

    A complaint about a sender the same end user complained about in the last
    3 years joins that case, opens it again if it was closed, and answers
    `200`. Any other complaint starts a case and answers `201`.

    If someone's life is threatened, tell them to call 000 and use
    `POST /life-threatening-reports` instead.

    Args:
        idempotency_key (str | Unset):
        body (CreateUnwelcomeCaseBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateUnwelcomeCaseResponse200 | CreateUnwelcomeCaseResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
