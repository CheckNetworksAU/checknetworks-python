from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.receive_sandbox_test_fax_body import ReceiveSandboxTestFaxBody
from ...models.receive_sandbox_test_fax_response_202 import ReceiveSandboxTestFaxResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: ReceiveSandboxTestFaxBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/sandbox/fax/inbound",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ReceiveSandboxTestFaxResponse202 | None:
    if response.status_code == 202:
        response_202 = ReceiveSandboxTestFaxResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ReceiveSandboxTestFaxResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ReceiveSandboxTestFaxBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ReceiveSandboxTestFaxResponse202]:
    """ Receive a Test Fax

     >**Required Scope(s):** fax:send

    **Sandbox only.** Call it on `https://api.checknetworks.dev`. Production
    answers `404`.

    A test fax arrives on one of your fax numbers a few seconds later. It
    carries a one-page sample document and comes from `61255500199`. It is
    received as a real fax is. We store it, route it as the number's fax
    settings say and add it to your fax history, and `fax.received` fires.
    The sandbox sends no email, so a fax routed to email reaches no inbox.

    The number must be one of yours and on a fax plan. A number that isn't
    yours answers `404`. One on no fax plan answers `422`.

    A key for one end user can use only a number on one of that end user's
    fax plans. Any other number answers `404`.

    The call answers `202` with the fax's id. Read it with
    `GET /fax/documents/{id}` once it has arrived.

    Args:
        idempotency_key (str | Unset):
        body (ReceiveSandboxTestFaxBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReceiveSandboxTestFaxResponse202]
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
    body: ReceiveSandboxTestFaxBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | ReceiveSandboxTestFaxResponse202 | None:
    """ Receive a Test Fax

     >**Required Scope(s):** fax:send

    **Sandbox only.** Call it on `https://api.checknetworks.dev`. Production
    answers `404`.

    A test fax arrives on one of your fax numbers a few seconds later. It
    carries a one-page sample document and comes from `61255500199`. It is
    received as a real fax is. We store it, route it as the number's fax
    settings say and add it to your fax history, and `fax.received` fires.
    The sandbox sends no email, so a fax routed to email reaches no inbox.

    The number must be one of yours and on a fax plan. A number that isn't
    yours answers `404`. One on no fax plan answers `422`.

    A key for one end user can use only a number on one of that end user's
    fax plans. Any other number answers `404`.

    The call answers `202` with the fax's id. Read it with
    `GET /fax/documents/{id}` once it has arrived.

    Args:
        idempotency_key (str | Unset):
        body (ReceiveSandboxTestFaxBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReceiveSandboxTestFaxResponse202
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: ReceiveSandboxTestFaxBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ReceiveSandboxTestFaxResponse202]:
    """ Receive a Test Fax

     >**Required Scope(s):** fax:send

    **Sandbox only.** Call it on `https://api.checknetworks.dev`. Production
    answers `404`.

    A test fax arrives on one of your fax numbers a few seconds later. It
    carries a one-page sample document and comes from `61255500199`. It is
    received as a real fax is. We store it, route it as the number's fax
    settings say and add it to your fax history, and `fax.received` fires.
    The sandbox sends no email, so a fax routed to email reaches no inbox.

    The number must be one of yours and on a fax plan. A number that isn't
    yours answers `404`. One on no fax plan answers `422`.

    A key for one end user can use only a number on one of that end user's
    fax plans. Any other number answers `404`.

    The call answers `202` with the fax's id. Read it with
    `GET /fax/documents/{id}` once it has arrived.

    Args:
        idempotency_key (str | Unset):
        body (ReceiveSandboxTestFaxBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReceiveSandboxTestFaxResponse202]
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
    body: ReceiveSandboxTestFaxBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | ReceiveSandboxTestFaxResponse202 | None:
    """ Receive a Test Fax

     >**Required Scope(s):** fax:send

    **Sandbox only.** Call it on `https://api.checknetworks.dev`. Production
    answers `404`.

    A test fax arrives on one of your fax numbers a few seconds later. It
    carries a one-page sample document and comes from `61255500199`. It is
    received as a real fax is. We store it, route it as the number's fax
    settings say and add it to your fax history, and `fax.received` fires.
    The sandbox sends no email, so a fax routed to email reaches no inbox.

    The number must be one of yours and on a fax plan. A number that isn't
    yours answers `404`. One on no fax plan answers `422`.

    A key for one end user can use only a number on one of that end user's
    fax plans. Any other number answers `404`.

    The call answers `202` with the fax's id. Read it with
    `GET /fax/documents/{id}` once it has arrived.

    Args:
        idempotency_key (str | Unset):
        body (ReceiveSandboxTestFaxBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReceiveSandboxTestFaxResponse202
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
