from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_end_user_credit_notice_body import CreateEndUserCreditNoticeBody
from ...models.create_end_user_credit_notice_response_201 import CreateEndUserCreditNoticeResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: CreateEndUserCreditNoticeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/credit-notices".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateEndUserCreditNoticeResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateEndUserCreditNoticeResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateEndUserCreditNoticeResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserCreditNoticeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserCreditNoticeResponse201 | Error]:
    """ Give an End User a Suspension or Disconnection Notice

     >**Required Scope(s):** end-users:update

    Emails the end user the notice now, in your name, listing everything
    they have overdue. It says the day it was issued and the first day you
    could act, 5 working days later. It works whether or not your payment
    reminders are on.

    Where we can't email them, give them the notice yourself and send
    `givenOn` and `method` to record it. We then email nothing, and the 5
    working days run from `givenOn`.

    - A `suspension` notice comes before suspending them for non-payment. A
      `disconnection` notice comes before ending one of their services for
      non-payment, and is needed even after a suspension.
    - The call answers 422 on `kind`, with the reason in the message, when
      you bill the end user yourself, when nothing is overdue that you can
      act on, when a financial hardship case or a safety review stops
      reminders to them, or when the email could not be sent.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserCreditNoticeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserCreditNoticeResponse201 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserCreditNoticeBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserCreditNoticeResponse201 | Error | None:
    """ Give an End User a Suspension or Disconnection Notice

     >**Required Scope(s):** end-users:update

    Emails the end user the notice now, in your name, listing everything
    they have overdue. It says the day it was issued and the first day you
    could act, 5 working days later. It works whether or not your payment
    reminders are on.

    Where we can't email them, give them the notice yourself and send
    `givenOn` and `method` to record it. We then email nothing, and the 5
    working days run from `givenOn`.

    - A `suspension` notice comes before suspending them for non-payment. A
      `disconnection` notice comes before ending one of their services for
      non-payment, and is needed even after a suspension.
    - The call answers 422 on `kind`, with the reason in the message, when
      you bill the end user yourself, when nothing is overdue that you can
      act on, when a financial hardship case or a safety review stops
      reminders to them, or when the email could not be sent.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserCreditNoticeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserCreditNoticeResponse201 | Error
     """


    return sync_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserCreditNoticeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserCreditNoticeResponse201 | Error]:
    """ Give an End User a Suspension or Disconnection Notice

     >**Required Scope(s):** end-users:update

    Emails the end user the notice now, in your name, listing everything
    they have overdue. It says the day it was issued and the first day you
    could act, 5 working days later. It works whether or not your payment
    reminders are on.

    Where we can't email them, give them the notice yourself and send
    `givenOn` and `method` to record it. We then email nothing, and the 5
    working days run from `givenOn`.

    - A `suspension` notice comes before suspending them for non-payment. A
      `disconnection` notice comes before ending one of their services for
      non-payment, and is needed even after a suspension.
    - The call answers 422 on `kind`, with the reason in the message, when
      you bill the end user yourself, when nothing is overdue that you can
      act on, when a financial hardship case or a safety review stops
      reminders to them, or when the email could not be sent.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserCreditNoticeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserCreditNoticeResponse201 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserCreditNoticeBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserCreditNoticeResponse201 | Error | None:
    """ Give an End User a Suspension or Disconnection Notice

     >**Required Scope(s):** end-users:update

    Emails the end user the notice now, in your name, listing everything
    they have overdue. It says the day it was issued and the first day you
    could act, 5 working days later. It works whether or not your payment
    reminders are on.

    Where we can't email them, give them the notice yourself and send
    `givenOn` and `method` to record it. We then email nothing, and the 5
    working days run from `givenOn`.

    - A `suspension` notice comes before suspending them for non-payment. A
      `disconnection` notice comes before ending one of their services for
      non-payment, and is needed even after a suspension.
    - The call answers 422 on `kind`, with the reason in the message, when
      you bill the end user yourself, when nothing is overdue that you can
      act on, when a financial hardship case or a safety review stops
      reminders to them, or when the email could not be sent.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserCreditNoticeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserCreditNoticeResponse201 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
