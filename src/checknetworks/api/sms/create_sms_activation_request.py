from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_sms_activation_request_body import CreateSmsActivationRequestBody
from ...models.create_sms_activation_request_response_201 import CreateSmsActivationRequestResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateSmsActivationRequestBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/sms/activation-requests",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateSmsActivationRequestResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateSmsActivationRequestResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateSmsActivationRequestResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateSmsActivationRequestBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateSmsActivationRequestResponse201 | Error]:
    """ Ask to Activate SMS

     >**Required Scope(s):** sms-senders:create

    Asks us to activate SMS sending on your account. The Scams Prevention
    Framework treats wholesale SMS as a high-risk service, so our team confirms
    what your messages are for before you send, and may call you. It is the
    portal's **SMS → Activation** form.

    Until SMS is activated, `POST /sms` and `POST /sms/bulk` answer `403`
    with `sms_not_activated`. Messages to your mobile numbers are delivered
    either way. `GET /account/summary` shows the state in `sms`.

    The request lands as `requested`. Follow it with
    `GET /sms/activation-requests/{id}`, or wait for the
    `sms.activation.decided` webhook. One at a time: the call answers `409`
    while a request is waiting, and once SMS is active or suspended. After a
    decline you may ask again.

    The account's own: a key limited to one end user can't call it.

    Args:
        idempotency_key (str | Unset):
        body (CreateSmsActivationRequestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateSmsActivationRequestResponse201 | Error]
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
    body: CreateSmsActivationRequestBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateSmsActivationRequestResponse201 | Error | None:
    """ Ask to Activate SMS

     >**Required Scope(s):** sms-senders:create

    Asks us to activate SMS sending on your account. The Scams Prevention
    Framework treats wholesale SMS as a high-risk service, so our team confirms
    what your messages are for before you send, and may call you. It is the
    portal's **SMS → Activation** form.

    Until SMS is activated, `POST /sms` and `POST /sms/bulk` answer `403`
    with `sms_not_activated`. Messages to your mobile numbers are delivered
    either way. `GET /account/summary` shows the state in `sms`.

    The request lands as `requested`. Follow it with
    `GET /sms/activation-requests/{id}`, or wait for the
    `sms.activation.decided` webhook. One at a time: the call answers `409`
    while a request is waiting, and once SMS is active or suspended. After a
    decline you may ask again.

    The account's own: a key limited to one end user can't call it.

    Args:
        idempotency_key (str | Unset):
        body (CreateSmsActivationRequestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateSmsActivationRequestResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateSmsActivationRequestBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateSmsActivationRequestResponse201 | Error]:
    """ Ask to Activate SMS

     >**Required Scope(s):** sms-senders:create

    Asks us to activate SMS sending on your account. The Scams Prevention
    Framework treats wholesale SMS as a high-risk service, so our team confirms
    what your messages are for before you send, and may call you. It is the
    portal's **SMS → Activation** form.

    Until SMS is activated, `POST /sms` and `POST /sms/bulk` answer `403`
    with `sms_not_activated`. Messages to your mobile numbers are delivered
    either way. `GET /account/summary` shows the state in `sms`.

    The request lands as `requested`. Follow it with
    `GET /sms/activation-requests/{id}`, or wait for the
    `sms.activation.decided` webhook. One at a time: the call answers `409`
    while a request is waiting, and once SMS is active or suspended. After a
    decline you may ask again.

    The account's own: a key limited to one end user can't call it.

    Args:
        idempotency_key (str | Unset):
        body (CreateSmsActivationRequestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateSmsActivationRequestResponse201 | Error]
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
    body: CreateSmsActivationRequestBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateSmsActivationRequestResponse201 | Error | None:
    """ Ask to Activate SMS

     >**Required Scope(s):** sms-senders:create

    Asks us to activate SMS sending on your account. The Scams Prevention
    Framework treats wholesale SMS as a high-risk service, so our team confirms
    what your messages are for before you send, and may call you. It is the
    portal's **SMS → Activation** form.

    Until SMS is activated, `POST /sms` and `POST /sms/bulk` answer `403`
    with `sms_not_activated`. Messages to your mobile numbers are delivered
    either way. `GET /account/summary` shows the state in `sms`.

    The request lands as `requested`. Follow it with
    `GET /sms/activation-requests/{id}`, or wait for the
    `sms.activation.decided` webhook. One at a time: the call answers `409`
    while a request is waiting, and once SMS is active or suspended. After a
    decline you may ask again.

    The account's own: a key limited to one end user can't call it.

    Args:
        idempotency_key (str | Unset):
        body (CreateSmsActivationRequestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateSmsActivationRequestResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
