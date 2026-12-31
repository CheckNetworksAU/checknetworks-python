from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_unwelcome_case_letter_body import CreateUnwelcomeCaseLetterBody
from ...models.create_unwelcome_case_letter_response_201 import CreateUnwelcomeCaseLetterResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    case_id: str,
    *,
    body: CreateUnwelcomeCaseLetterBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/unwelcome-cases/{case_id}/letters".format(case_id=quote(str(case_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateUnwelcomeCaseLetterResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateUnwelcomeCaseLetterResponse201.from_dict(response.json())



        return response_201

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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateUnwelcomeCaseLetterResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    case_id: str,
    *,
    client: AuthenticatedClient,
    body: CreateUnwelcomeCaseLetterBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateUnwelcomeCaseLetterResponse201 | Error]:
    """ Send or Prepare a Case Letter

     >**Required Scope(s):** safety:update

    Words a letter from your template and keeps it on the case. With
    `delivery: email` we email it in your name now. With `delivery: own` it is
    prepared for you to send yourself: `subject` and `body` are its words, and
    it counts once you mark it sent. Preparing a letter again replaces the one
    not sent.

    `acknowledgement` and `options` go to your end user, and the rest to the
    sender. A letter the case isn't ready for answers `409`, for example a
    warning with no consent, or a second warning before the first. So does one
    we can't email, with the reason.

    Args:
        case_id (str):
        idempotency_key (str | Unset):
        body (CreateUnwelcomeCaseLetterBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateUnwelcomeCaseLetterResponse201 | Error]
     """


    kwargs = _get_kwargs(
        case_id=case_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    case_id: str,
    *,
    client: AuthenticatedClient,
    body: CreateUnwelcomeCaseLetterBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateUnwelcomeCaseLetterResponse201 | Error | None:
    """ Send or Prepare a Case Letter

     >**Required Scope(s):** safety:update

    Words a letter from your template and keeps it on the case. With
    `delivery: email` we email it in your name now. With `delivery: own` it is
    prepared for you to send yourself: `subject` and `body` are its words, and
    it counts once you mark it sent. Preparing a letter again replaces the one
    not sent.

    `acknowledgement` and `options` go to your end user, and the rest to the
    sender. A letter the case isn't ready for answers `409`, for example a
    warning with no consent, or a second warning before the first. So does one
    we can't email, with the reason.

    Args:
        case_id (str):
        idempotency_key (str | Unset):
        body (CreateUnwelcomeCaseLetterBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateUnwelcomeCaseLetterResponse201 | Error
     """


    return sync_detailed(
        case_id=case_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    case_id: str,
    *,
    client: AuthenticatedClient,
    body: CreateUnwelcomeCaseLetterBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateUnwelcomeCaseLetterResponse201 | Error]:
    """ Send or Prepare a Case Letter

     >**Required Scope(s):** safety:update

    Words a letter from your template and keeps it on the case. With
    `delivery: email` we email it in your name now. With `delivery: own` it is
    prepared for you to send yourself: `subject` and `body` are its words, and
    it counts once you mark it sent. Preparing a letter again replaces the one
    not sent.

    `acknowledgement` and `options` go to your end user, and the rest to the
    sender. A letter the case isn't ready for answers `409`, for example a
    warning with no consent, or a second warning before the first. So does one
    we can't email, with the reason.

    Args:
        case_id (str):
        idempotency_key (str | Unset):
        body (CreateUnwelcomeCaseLetterBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateUnwelcomeCaseLetterResponse201 | Error]
     """


    kwargs = _get_kwargs(
        case_id=case_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    case_id: str,
    *,
    client: AuthenticatedClient,
    body: CreateUnwelcomeCaseLetterBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateUnwelcomeCaseLetterResponse201 | Error | None:
    """ Send or Prepare a Case Letter

     >**Required Scope(s):** safety:update

    Words a letter from your template and keeps it on the case. With
    `delivery: email` we email it in your name now. With `delivery: own` it is
    prepared for you to send yourself: `subject` and `body` are its words, and
    it counts once you mark it sent. Preparing a letter again replaces the one
    not sent.

    `acknowledgement` and `options` go to your end user, and the rest to the
    sender. A letter the case isn't ready for answers `409`, for example a
    warning with no consent, or a second warning before the first. So does one
    we can't email, with the reason.

    Args:
        case_id (str):
        idempotency_key (str | Unset):
        body (CreateUnwelcomeCaseLetterBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateUnwelcomeCaseLetterResponse201 | Error
     """


    return (await asyncio_detailed(
        case_id=case_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
