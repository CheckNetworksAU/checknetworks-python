from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.record_end_user_hardship_review_body import RecordEndUserHardshipReviewBody
from ...models.record_end_user_hardship_review_response_201 import RecordEndUserHardshipReviewResponse201
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    case_id: UUID,
    *,
    body: RecordEndUserHardshipReviewBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/hardship/{case_id}/reviews".format(end_user=quote(str(end_user), safe=""),case_id=quote(str(case_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RecordEndUserHardshipReviewResponse201 | None:
    if response.status_code == 201:
        response_201 = RecordEndUserHardshipReviewResponse201.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | RecordEndUserHardshipReviewResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    case_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RecordEndUserHardshipReviewBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RecordEndUserHardshipReviewResponse201]:
    """ Record a Hardship Review Request

     >**Required Scope(s):** retail-cases:update

    Records that the end user told you their circumstances have changed, so
    their `active` arrangement must be reviewed. The review is due 5 business
    days after `requestedOn`. We remind you before then, and once after. It
    answers 409 while a review is open, or when the arrangement is not active.

    Finish it one of three ways: keep the arrangement as it is with
    `/reviews/keep`, offer new terms with `/offers`, or end it with `/close`.
    The end user is told each time.

    **Your obligations.** The Telecommunications (Financial Hardship)
    Industry Standard 2024 sets the 5 business days. You are responsible for
    meeting them.

    Args:
        end_user (str):
        case_id (UUID):
        idempotency_key (str | Unset):
        body (RecordEndUserHardshipReviewBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordEndUserHardshipReviewResponse201]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
case_id=case_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    case_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RecordEndUserHardshipReviewBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | RecordEndUserHardshipReviewResponse201 | None:
    """ Record a Hardship Review Request

     >**Required Scope(s):** retail-cases:update

    Records that the end user told you their circumstances have changed, so
    their `active` arrangement must be reviewed. The review is due 5 business
    days after `requestedOn`. We remind you before then, and once after. It
    answers 409 while a review is open, or when the arrangement is not active.

    Finish it one of three ways: keep the arrangement as it is with
    `/reviews/keep`, offer new terms with `/offers`, or end it with `/close`.
    The end user is told each time.

    **Your obligations.** The Telecommunications (Financial Hardship)
    Industry Standard 2024 sets the 5 business days. You are responsible for
    meeting them.

    Args:
        end_user (str):
        case_id (UUID):
        idempotency_key (str | Unset):
        body (RecordEndUserHardshipReviewBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordEndUserHardshipReviewResponse201
     """


    return sync_detailed(
        end_user=end_user,
case_id=case_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    case_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RecordEndUserHardshipReviewBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RecordEndUserHardshipReviewResponse201]:
    """ Record a Hardship Review Request

     >**Required Scope(s):** retail-cases:update

    Records that the end user told you their circumstances have changed, so
    their `active` arrangement must be reviewed. The review is due 5 business
    days after `requestedOn`. We remind you before then, and once after. It
    answers 409 while a review is open, or when the arrangement is not active.

    Finish it one of three ways: keep the arrangement as it is with
    `/reviews/keep`, offer new terms with `/offers`, or end it with `/close`.
    The end user is told each time.

    **Your obligations.** The Telecommunications (Financial Hardship)
    Industry Standard 2024 sets the 5 business days. You are responsible for
    meeting them.

    Args:
        end_user (str):
        case_id (UUID):
        idempotency_key (str | Unset):
        body (RecordEndUserHardshipReviewBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordEndUserHardshipReviewResponse201]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
case_id=case_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    case_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RecordEndUserHardshipReviewBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | RecordEndUserHardshipReviewResponse201 | None:
    """ Record a Hardship Review Request

     >**Required Scope(s):** retail-cases:update

    Records that the end user told you their circumstances have changed, so
    their `active` arrangement must be reviewed. The review is due 5 business
    days after `requestedOn`. We remind you before then, and once after. It
    answers 409 while a review is open, or when the arrangement is not active.

    Finish it one of three ways: keep the arrangement as it is with
    `/reviews/keep`, offer new terms with `/offers`, or end it with `/close`.
    The end user is told each time.

    **Your obligations.** The Telecommunications (Financial Hardship)
    Industry Standard 2024 sets the 5 business days. You are responsible for
    meeting them.

    Args:
        end_user (str):
        case_id (UUID):
        idempotency_key (str | Unset):
        body (RecordEndUserHardshipReviewBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordEndUserHardshipReviewResponse201
     """


    return (await asyncio_detailed(
        end_user=end_user,
case_id=case_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
