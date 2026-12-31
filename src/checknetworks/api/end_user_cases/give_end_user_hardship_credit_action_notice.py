from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.give_end_user_hardship_credit_action_notice_body import GiveEndUserHardshipCreditActionNoticeBody
from ...models.give_end_user_hardship_credit_action_notice_response_201 import GiveEndUserHardshipCreditActionNoticeResponse201
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    case_id: UUID,
    *,
    body: GiveEndUserHardshipCreditActionNoticeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/hardship/{case_id}/credit-action-notices".format(end_user=quote(str(end_user), safe=""),case_id=quote(str(case_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GiveEndUserHardshipCreditActionNoticeResponse201 | None:
    if response.status_code == 201:
        response_201 = GiveEndUserHardshipCreditActionNoticeResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GiveEndUserHardshipCreditActionNoticeResponse201]:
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
    body: GiveEndUserHardshipCreditActionNoticeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | GiveEndUserHardshipCreditActionNoticeResponse201]:
    """ Give Notice of Credit Action

     >**Required Scope(s):** retail-cases:update

    Emails the end user written notice that you will restrict, suspend or
    disconnect their service, on an arrangement that ended as `not_kept`. It
    names the action, the day, your reasons, every charge and what happens to
    their other services, and says who they can contact.

    `actionOn` must leave 10 full business days after today. The notice allows
    the action it names and no other. The call answers 409 until you have
    offered a review and tried to contact them. The case's
    `creditAction.missing` says what is left.

    If `status` is not `sent`, our email did not reach them. Give them the
    notice yourself, then record it at `/credit-action-notices/given`.

    An `Idempotency-Key` is required. A retry replays the first answer and
    never sends a second notice.

    **Your obligations.** The Telecommunications (Financial Hardship)
    Industry Standard 2024 allows this only as a last resort. You are
    responsible for what the notice says.

    Args:
        end_user (str):
        case_id (UUID):
        idempotency_key (str | Unset):
        body (GiveEndUserHardshipCreditActionNoticeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GiveEndUserHardshipCreditActionNoticeResponse201]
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
    body: GiveEndUserHardshipCreditActionNoticeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | GiveEndUserHardshipCreditActionNoticeResponse201 | None:
    """ Give Notice of Credit Action

     >**Required Scope(s):** retail-cases:update

    Emails the end user written notice that you will restrict, suspend or
    disconnect their service, on an arrangement that ended as `not_kept`. It
    names the action, the day, your reasons, every charge and what happens to
    their other services, and says who they can contact.

    `actionOn` must leave 10 full business days after today. The notice allows
    the action it names and no other. The call answers 409 until you have
    offered a review and tried to contact them. The case's
    `creditAction.missing` says what is left.

    If `status` is not `sent`, our email did not reach them. Give them the
    notice yourself, then record it at `/credit-action-notices/given`.

    An `Idempotency-Key` is required. A retry replays the first answer and
    never sends a second notice.

    **Your obligations.** The Telecommunications (Financial Hardship)
    Industry Standard 2024 allows this only as a last resort. You are
    responsible for what the notice says.

    Args:
        end_user (str):
        case_id (UUID):
        idempotency_key (str | Unset):
        body (GiveEndUserHardshipCreditActionNoticeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GiveEndUserHardshipCreditActionNoticeResponse201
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
    body: GiveEndUserHardshipCreditActionNoticeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | GiveEndUserHardshipCreditActionNoticeResponse201]:
    """ Give Notice of Credit Action

     >**Required Scope(s):** retail-cases:update

    Emails the end user written notice that you will restrict, suspend or
    disconnect their service, on an arrangement that ended as `not_kept`. It
    names the action, the day, your reasons, every charge and what happens to
    their other services, and says who they can contact.

    `actionOn` must leave 10 full business days after today. The notice allows
    the action it names and no other. The call answers 409 until you have
    offered a review and tried to contact them. The case's
    `creditAction.missing` says what is left.

    If `status` is not `sent`, our email did not reach them. Give them the
    notice yourself, then record it at `/credit-action-notices/given`.

    An `Idempotency-Key` is required. A retry replays the first answer and
    never sends a second notice.

    **Your obligations.** The Telecommunications (Financial Hardship)
    Industry Standard 2024 allows this only as a last resort. You are
    responsible for what the notice says.

    Args:
        end_user (str):
        case_id (UUID):
        idempotency_key (str | Unset):
        body (GiveEndUserHardshipCreditActionNoticeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GiveEndUserHardshipCreditActionNoticeResponse201]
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
    body: GiveEndUserHardshipCreditActionNoticeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | GiveEndUserHardshipCreditActionNoticeResponse201 | None:
    """ Give Notice of Credit Action

     >**Required Scope(s):** retail-cases:update

    Emails the end user written notice that you will restrict, suspend or
    disconnect their service, on an arrangement that ended as `not_kept`. It
    names the action, the day, your reasons, every charge and what happens to
    their other services, and says who they can contact.

    `actionOn` must leave 10 full business days after today. The notice allows
    the action it names and no other. The call answers 409 until you have
    offered a review and tried to contact them. The case's
    `creditAction.missing` says what is left.

    If `status` is not `sent`, our email did not reach them. Give them the
    notice yourself, then record it at `/credit-action-notices/given`.

    An `Idempotency-Key` is required. A retry replays the first answer and
    never sends a second notice.

    **Your obligations.** The Telecommunications (Financial Hardship)
    Industry Standard 2024 allows this only as a last resort. You are
    responsible for what the notice says.

    Args:
        end_user (str):
        case_id (UUID):
        idempotency_key (str | Unset):
        body (GiveEndUserHardshipCreditActionNoticeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GiveEndUserHardshipCreditActionNoticeResponse201
     """


    return (await asyncio_detailed(
        end_user=end_user,
case_id=case_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
